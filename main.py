import pickle
import os
from app.models import Book
from app.utils import input_logger, validate_data

class LibraryManager:
    def __init__(self):
        self.filename = "library.dat"
        self.books = self.load_data()

    @input_logger
    def add_book(self, title, author, isbn):
        new_book = Book(title, author, isbn)
        self.books.append(new_book)

    def save_data(self):
        with open(self.filename, "wb") as f:
            pickle.dump(self.books, f)

    def load_data(self):
        if not os.path.exists(self.filename):
            return []
        try:
            with open(self.filename, "rb") as f:
                return pickle.load(f)
        except:
            return []

def main():
    manager = LibraryManager()
    
    while True:
        print("\n도서 관리 시스템")
        print("1. 도서 등록  2. 목록 출력  3. 종료")
        menu = input("메뉴 선택: ")

        if menu == "1":
            try:
                t = input("제목: ")
                a = input("저자: ")
                i = input("ISBN (숫자): ")
                
                validate_data(t, a, i)
                manager.add_book(t, a, i)
                print("등록 완료!")
            
            except ValueError as e:
                print(f"입력 오류: {e}")
            except TypeError as e:
                print(f"형식 오류: {e}")
            except Exception as e:
                print(f"알 수 없는 에러 발생: {e}")

        elif menu == "2":
            if not manager.books:
                print("등록된 책이 없습니다.")
            else:
                for b in manager.books:
                    print(b.get_info())

        elif menu == "3":
            manager.save_data()
            print("데이터를 저장하고 종료합니다.")
            break

if __name__ == "__main__":
    main()