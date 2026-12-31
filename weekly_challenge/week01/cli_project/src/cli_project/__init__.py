# vscode의 ask 모드로 ai 사용 및 문법적인 부분 (이 부분 이런 의도로 만들려고 하는데 이렇게 해도 되나? or 이 부분 이런 의도로 만들건데 문법 알려줘.)
# ex) argparse 개념과 문법 알려줘
# 위에서 언급한 정도로 ai 사용했습니다. 다만 "만들어줘" 라고는 쓰지는 않았습니다.
import argparse
import time

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--difficulty",
        choices=["easy","normal"],
        default = "easy"
    )
    args = parser.parse_args()

    if args.difficulty == "easy":
        run_easy()
    elif args.difficulty == "normal":
        run_normal()

#---------------------------------------------------------------------
def run_easy() -> None:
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
        if not command: # 아무 입력 없이 엔터친 경우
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

#---------------------------------------------------------------------

def run_normal():
    print()
    print("●▅▇█▇▆▅▄▇")
    print("당신은 잠긴 연구실에서 깨어났습니다.")
    print("단서를 찾아 탈출하세요.")
    
    card = False # 카드키 소유 여부를 담는 변수
    files = {
            "memo.txt": "보안 규정상 비밀번호는 \"공개\"하지 않습니다.",
            "log.txt": "19:20 실험 시작\n21:47 비상 잠금 시스템 가동",
            ".locker":"카드 보관함 비밀번호 89벩궭"
        }
    file_count = 0 # 서류더미를 뒤적거린 횟수, 3번 뒤적이면 답이 나옴.
    sleep_count = 0 # 잠 잔 횟수를 카운트, 
    
    while True:
        print("""
            0. 게임을 종료한다
            1. 출입문을 살펴본다
            2. 컴퓨터를 확인한다
            3. 책상 위의 서류 더미를 뒤저본다
            4. 카드 보관함을 살펴본다
            5. 잠을 잔다
        
        """)
        command = input("어떤 행동을 할까? (번호 선택): ")
        print() # 가시성을 위해 한줄 띄움

        # 1. 잘못된 입력에 대한 검사
        if command not in ("0","1","2","3","4","5"):
            print("0~5번 중 하나를 선택하세요")
            continue

        # 2. 정상적인 동작에 대한 처리
        if command == "0":
            break
        elif command == "1": # 출입문을 확인
            print("출입문을 살펴본다...\n")
            if card:
                print(r'''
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

''')
                print(">>> 탈출 성공!!")
                break
            else:
                print('''
    ╔══════════════╗
    ║              ║
    ║     ┌──┐     ║
    ║   ┌─┴──┴─┐   ║
    ║   │  ●   │   ║
    ║   │      │   ║
    ║   └──────┘   ║
    ║              ║
    ╚══════════════╝
''')
                print(">>> 문이 잠겨있다...")
                print(">>> 카드키가 필요할듯하다.")
        elif command == "2": # 컴퓨터를 확인
            print("""
+---------------------------------------+
|  [ 사용 가능한 명령어 ]                   |
|                                       |
|  ls            : 파일 목록 확인          |
|  cat [파일명]   : 파일 내용 읽기           |
|  exit          : 컴퓨터 끄기 (나가기)     |
+---------------------------------------+

""")
            while True:
                    command = input("mini> ").split()
                    if not command: # 아무 입력 없이 엔터친 경우
                        continue
            
                    if command[0] == 'exit':
                        break



                    elif command[0] == 'ls':
                        if len(command)==2 and command[1]=='-a': # 명령어가 ls로 시작할 때, "ls ?"" 형태이고 2번째 입력이 -a 인 경우
                            for name in files:
                                print(name)
                        elif len(command)==1:
                            for name in files:
                                if not name.startswith('.'):
                                    print(name)
                        else:
                            print("ls 또는 ls -a 형태로 입력하세요.")


                            
                    elif command[0] == 'cat':
                        if len(command)!=2:
                            print("\"cat 파일명\" 형태로 입력하세요.")
                            continue
                        filename = command[1]
                        if filename in files:
                            print(files[filename])
                        else:
                            print("파일이 존재하지 않습니다.")
                    else:
                        print("사용 가능한 명령어 형식이 아닙니다.")

        elif command == "3": # 서류더미 확인
            if file_count == 4: # 서류를 5번째 확인하려고 하는 경우
                print("더 이 서류를 확인할 수 없는듯 하다.")
                continue
            while True:
                print(r"""
               ___________
      /          /
     /  ~~~~~~  /_____
    /__________/     /
      /    ~~~~~~   /
   __/_____________/___
  /   ~~~~~~          /
 /   ~~~~~~          /
/___________________/

""")
                print("서류가 어지럽게 쌓여있다...")
                print("""
╔═══════════════════════════════╗
║  1. 서류를 뒤적인다.              ║
║  2. 다른 곳을 확인하러 간다.        ║
╚═══════════════════════════════╝
""")
                file_choice = input("나의 선택: ")
                if file_choice not in ("1","2"): # 다른 입력을 준 경우 (비정상 처리)
                    print(">>> 잘못된 입력입니다.")
                    continue
                if file_choice == "1":
                    if file_count == 0: # 처음 파일을 뒤적일 때
                        print(">>> 뒤적뒤적...")
                        print(">>> 더 찾아보면 뭐가 있을지도...?")
                    elif file_count == 1: # 2번째로 뒤적일 때
                        print(">>> 아무것도 없는 것 같다... 아마도?")
                    elif file_count == 2: # 3번째로 뒤적일 때
                        print(">>> 보관함 비밀번호는[..35]")
                        print(">>> 일부가 흐려서 잘 안보이는듯 하다.")
                    elif file_count == 3: # 4번째로 뒤적일 때
                        print(">>> 어라...? 머리가 어지럽다...")
                        time.sleep(5)
                        print(">>> 5초 후 정신을 차렸다.")
                        file_count +=1 # 이러면 file_count가 4가 됨.
                        break

                    file_count +=1
                elif file_choice == "2":
                    break
        elif command == "4": # 카드 보관함 확인
            while True:
                password = input("비밀번호를 입력하세요 (나가려면 back 입력):")
                if password == "back":
                    break
                if password == "8935":
                    if card:
                        print(">>> 보관함이 비어있다.")
                    else:
                        card = True
                        print('''
    +-----------------------+
    | [LAB] ACCESS CARD     |
    |  +---+                |
    |  |:::|                |
    |  +---+   =========    |
    |          =====        |
    +-----------------------+
''')
                        print(">>> 카드 획득")
                    break
                else:
                    print(">>> 비밀번호가 다릅니다!")
        elif command == "5":
            if sleep_count == 0:
                print("잠깐 잠에 들었다... 탈출해야 하는데...")
                time.sleep(2)
            elif sleep_count == 1:
                print("다시 잠이 들었다. 꿈에서 누군가 속석인다...")
                time.sleep(2)
            elif sleep_count == 2:
                print("숨겨져 있다? ... -a ...?")
                time.sleep(2)
            elif sleep_count >=3:
                print("깊은 잠에 빠져버렸다...")
                time.sleep(2)
                print("영원히 깨어나지 못했다. [탈출 실패 - 과수면]")
                break 
            sleep_count +=1