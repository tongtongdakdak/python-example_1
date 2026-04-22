def input_logger(func):
    def wrapper(title, author, isbn):
        print(f"\n데이터 처리중: {title} (저자: {author})")
        return func(title, author, isbn)
    return wrapper

def validate_data(title, author, isbn):
    if not title or not author:
        raise ValueError("제목과 저자 입력")
    if not isbn.isdigit():
        raise TypeError("ISBN은 숫자만")