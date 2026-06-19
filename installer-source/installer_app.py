import os
import sys
import traceback
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from installer_core import (
    MigrationError,
    app_base_dir,
    auto_detect_source_dir,
    codex_skills_dir,
    detect_install_state,
    find_codex_home,
    is_skill_dir,
    is_within,
    migrate_skills,
)


APP_TITLE = "小白 Skill 迁移工具"
SUCCESS_TEXT = (
    "迁移完成。\n\n"
    "现在你可以在对话中使用 $xiaobai 加上你的想法去调用这个 skill 了。\n"
    "如果没有生效，请重启 Codex。"
)


class SkillInstallerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("620x430")
        self.minsize(560, 390)
        self.configure(bg="#f6f7f9")
        self.resizable(False, False)

        self.source_dir = auto_detect_source_dir()
        self.codex_home = find_codex_home()
        self.skills_dir = codex_skills_dir(self.codex_home.path)
        self.state = None

        self._set_icon()
        self._build_ui()
        self.detect()

    def _set_icon(self):
        icon_path = resource_dir() / "xiaobai-ui-skill.ico"
        if icon_path.exists():
            try:
                self.iconbitmap(str(icon_path))
            except tk.TclError:
                pass

    def _build_ui(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Title.TLabel", background="#f6f7f9", foreground="#1f2937", font=("Microsoft YaHei UI", 16, "bold"))
        style.configure("Body.TLabel", background="#f6f7f9", foreground="#374151", font=("Microsoft YaHei UI", 9))
        style.configure("Path.TLabel", background="#ffffff", foreground="#111827", font=("Microsoft YaHei UI", 9))
        style.configure("Primary.TButton", font=("Microsoft YaHei UI", 10, "bold"), padding=(12, 7))
        style.configure("TButton", font=("Microsoft YaHei UI", 9), padding=(10, 6))

        outer = tk.Frame(self, bg="#f6f7f9", padx=18, pady=16)
        outer.pack(fill="both", expand=True)

        ttk.Label(outer, text="小白 Skill 迁移工具", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            outer,
            text="检测当前解压的 Skill 文件夹，并完整剪切到 Codex 指定技能目录。",
            style="Body.TLabel",
        ).pack(anchor="w", pady=(4, 14))

        panel = tk.Frame(outer, bg="#ffffff", padx=12, pady=12, highlightthickness=1, highlightbackground="#e5e7eb")
        panel.pack(fill="x")

        self.source_var = tk.StringVar()
        self.codex_var = tk.StringVar()
        self.result_var = tk.StringVar()

        self._path_row(panel, "当前路径", self.source_var, 0)
        self._path_row(panel, "Codex 技能目录", self.codex_var, 1)
        self._path_row(panel, "检测结果", self.result_var, 2)

        buttons = tk.Frame(outer, bg="#f6f7f9")
        buttons.pack(fill="x", pady=12)

        self.migrate_btn = ttk.Button(buttons, text="一键迁移到 Codex 技能目录", style="Primary.TButton", command=self.migrate)
        self.migrate_btn.pack(side="left")

        ttk.Button(buttons, text="重新检测", command=self.detect).pack(side="left", padx=(8, 0))
        ttk.Button(buttons, text="选择 Skill 所在文件夹", command=self.choose_source).pack(side="left", padx=(8, 0))
        ttk.Button(buttons, text="打开 Codex 目录", command=self.open_codex_dir).pack(side="right")

        self.log = tk.Text(
            outer,
            height=9,
            wrap="word",
            bg="#111827",
            fg="#e5e7eb",
            insertbackground="#e5e7eb",
            relief="flat",
            font=("Microsoft YaHei UI", 9),
        )
        self.log.pack(fill="both", expand=True)
        self.log.configure(state="disabled")

    def _path_row(self, parent, label, variable, row):
        ttk.Label(parent, text=f"{label}：", style="Body.TLabel").grid(row=row, column=0, sticky="nw", pady=5)
        value = ttk.Label(parent, textvariable=variable, style="Path.TLabel", wraplength=430)
        value.grid(row=row, column=1, sticky="we", pady=5)
        parent.grid_columnconfigure(1, weight=1)

    def write_log(self, message):
        self.log.configure(state="normal")
        self.log.insert("end", message + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def detect(self):
        self.codex_home = find_codex_home()
        self.skills_dir = codex_skills_dir(self.codex_home.path)
        self.state = detect_install_state(self.source_dir, self.skills_dir)

        self.source_var.set(str(self.source_dir))
        self.codex_var.set(str(self.skills_dir))

        if not self.state.skill_roots:
            installed = self._installed_xiaobai_dirs()
            if installed:
                names = "、".join(item.name for item in installed)
                self.result_var.set(f"当前路径未发现待迁移 Skill；Codex 中已安装：{names}")
                self.migrate_btn.configure(state="disabled")
                self.write_log(f"检测：Codex skills 目录中已存在 {names}。现在可以尝试使用 $xiaobai。")
                return
            self.result_var.set("未检测到有效 Skill 文件夹。可以选择包含 SKILL.md 的文件夹或其上级目录。")
            self.migrate_btn.configure(state="disabled")
            self.write_log("检测：未找到 Skill。")
            return

        names = "、".join(skill.name for skill in self.state.skill_roots)
        if self.state.already_in_codex_skills:
            self.result_var.set(f"已在 Codex 技能目录中：{names}")
            self.migrate_btn.configure(state="disabled")
            self.write_log(f"检测：{names} 已经在 Codex skills 目录，无需迁移。")
        else:
            self.result_var.set(f"发现可迁移 Skill：{names}")
            self.migrate_btn.configure(state="normal")
            self.write_log(f"检测：发现 {names}，可一键迁移。Codex 目录来源：{self.codex_home.method}。")

    def choose_source(self):
        selected = filedialog.askdirectory(title="选择 Skill 文件夹或包含 Skill 的上级目录")
        if selected:
            self.source_dir = Path(selected)
            self.detect()

    def migrate(self):
        try:
            self.state = detect_install_state(self.source_dir, self.skills_dir)
            if not self.state.skill_roots:
                messagebox.showwarning(APP_TITLE, "当前路径没有检测到有效的 Skill 文件夹。")
                return

            running_dir = app_base_dir()
            for skill in self.state.skill_roots:
                if is_within(running_dir, skill):
                    messagebox.showerror(
                        APP_TITLE,
                        "当前 EXE 位于要迁移的 Skill 文件夹内部，Windows 可能无法完整剪切正在运行的程序。\n\n"
                        "请把本工具放到 Skill 文件夹外层后再运行。",
                    )
                    return

            names = "、".join(skill.name for skill in self.state.skill_roots)
            confirmed = messagebox.askyesno(
                APP_TITLE,
                f"将完整剪切以下 Skill 到 Codex 技能目录：\n\n{names}\n\n目标目录：\n{self.skills_dir}\n\n如果目标已有同名文件夹，会自动追加数字，例如 xiaobai1。\n\n是否继续？",
            )
            if not confirmed:
                return

            result = migrate_skills(self.source_dir, self.skills_dir)
            moved_lines = [f"{item.source.name} -> {item.destination}" for item in result.moved]
            skipped_lines = [f"{item.name} 已在 Codex 目录，跳过" for item in result.skipped]

            self.write_log("迁移完成：")
            for line in moved_lines + skipped_lines:
                self.write_log("  " + line)

            messagebox.showinfo(APP_TITLE, SUCCESS_TEXT)
            self.source_dir = self.skills_dir
            self.detect()
        except MigrationError as exc:
            messagebox.showwarning(APP_TITLE, str(exc))
            self.write_log(f"迁移失败：{exc}")
        except Exception as exc:
            detail = traceback.format_exc()
            messagebox.showerror(APP_TITLE, f"迁移失败：{exc}")
            self.write_log("迁移失败：")
            self.write_log(detail)

    def open_codex_dir(self):
        self.skills_dir.mkdir(parents=True, exist_ok=True)
        os.startfile(str(self.skills_dir))

    def _installed_xiaobai_dirs(self):
        if not self.skills_dir.exists():
            return []
        return [
            child
            for child in sorted(self.skills_dir.iterdir(), key=lambda p: p.name.lower())
            if child.is_dir() and child.name.lower().startswith("xiaobai") and is_skill_dir(child)
        ]


def main():
    if sys.platform != "win32":
        messagebox.showwarning(APP_TITLE, "这个工具主要为 Windows Codex 桌面环境设计。")
    app = SkillInstallerApp()
    app.mainloop()


def resource_dir() -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)
    return app_base_dir()


if __name__ == "__main__":
    main()
