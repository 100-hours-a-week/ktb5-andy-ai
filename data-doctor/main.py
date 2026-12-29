def main():
    print ("======================================")
    print ("DATA-DOCTOR v1.0")
    print ("======================================")

    print ("1. csv파일 불러오기")
    print ("2. 데이터 품질 검사하기")
    print ("3. 데이터 정제하기")
    print ("4. json파일로 저장하기")
    print ("0. 종료하기")

    choice = input("메뉴를 선택하세요: ")
    print (f"선택한 메뉴는 {choice}")

if __name__ == "__main__":
    main()
