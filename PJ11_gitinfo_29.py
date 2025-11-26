import subprocess  

def run_git_command(command):
    result = subprocess.run(command, capture_output=True, text=True)
    return result.stdout.strip()  


last_commit = run_git_command(["git", "log", "-1", "--pretty=%H"])


student_info = "Студент №29"

build_text = f"Последний коммит: {last_commit}\n{student_info}"


with open("build_info.txt", "w", encoding="utf-8") as f:
    f.write(build_text)

print("Файл build_info.txt создан!")
