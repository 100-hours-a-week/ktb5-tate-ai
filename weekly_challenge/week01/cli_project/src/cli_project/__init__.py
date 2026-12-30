def main() -> None:
    print("당신은 잠긴 연구실에서 깨어났습니다.")
    print("컴퓨터에서 단서를 찾아 탈출하세요.")

    files = {
        "memo.txt": "비밀번호는 실험 시작 시각이다.",
        "log.txt": "21:47 실험 시작"
    }
    password = "2147"
    open_door = r'''
    ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣬⠙⣫⠟⢷⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⠁⠀⣿⠀⡼⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡟⠀⠀⡏⠀⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣀⡠⠤⠧⠀⡼⠁⣰⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⡠⠒⠉⢀⡠⠄⠀⠀⠀⠀⠈⠈⠑⢶⣄⡀⠀⠀⠀⠀⠀⠀
⠀⠀⢠⠋⠀⠀⡰⠋⠀⠀⠀⠀⠀⠀⠀⠀⠐⢆⠀⢻⡄⠀⠀⠀⠀⠀
⠀⢀⠇⠀⠀⠀⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢈⡆⠀⢹⡄⠀⠀⠀⠀
⠀⢸⠀⠀⠀⠀⠀⠀⣿⡵⠀⠀⠀⠀⣯⣷⠀⠀⠀⠀⠀⡷⢤⡀⠀⠀
⠀⢸⡀⠀⢀⠚⠁⠢⠀⠀⢄⣠⣆⡀⠀⠀⠛⠒⠐⠀⢀⡧⠼⢣⡀⠀
⠀⠀⢣⡀⠀⠁⠈⠀⠀⠀⠀⠀⠘⠀⠀⠀⠀⠀⠀⢀⡾⠁⠀⡌⣹⡞
⠀⠀⠀⠹⡏⠙⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡠⡴⠋⠀⠀⠀⠻⣟⡄
⠀⠀⠀⠁⣇⣀⠟⠉⠉⠀⠀⠀⠀⠀⠀⠀⠀⠉⠀⠀⠀⠀⢀⣤⡴⠃
⠀⠀⠀⠀⠀⠀⠈⡑⠒⠤⢤⣀⣀⣀⣀⣀⣀⣀⡠⠤⠔⠒⠉⠀⠀⠀

'''    

    while True:
        command = input("mini> ").split()
        if not command:
            continue

        if command[0] == 'exit':
            break
        elif command[0] == 'ls':
            for name in files:
                print(name)
        elif command[0] == 'cat':
            if len(command)!=2:
                print("\"cat 파일명\" 형태로 입력하세요.")
                continue
            filename = command[1]
            if filename in files:
                print(files[filename])
            else:
                print("파일이 존재하지 않습니다.")
        elif command[0] == 'unlock':
            if len(command)!=2:
                print("\"unlock 비밀번호\" 형태로 입력하세요.")
                continue
            if command[1]==password:
                print(open_door)
                print("문열림 탈출 성공!")
                break
            print("비밀번호가 틀림.")
        else:
            print("알 수 없는 명령어입니다.")
