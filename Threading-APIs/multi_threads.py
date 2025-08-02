import threading
import requests
import time

# 요청을 보낼 API URL 리스트 (예시용 placeholder API)
urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3",
    "https://jsonplaceholder.typicode.com/posts/4",
    "https://jsonplaceholder.typicode.com/posts/5",
]

# 결과를 저장할 리스트
responses = []


# API 호출 함수
def fetch_url(url, index):
    try:
        print(f"[Thread {index}] 요청 시작: {url}")
        response = requests.get(url)
        responses.append((index, response.json()))
        print(f"[Thread {index}] 응답 완료")
    except Exception as e:
        print(f"[Thread {index}] 오류 발생: {e}")


def main():
    start_time = time.time()

    threads = []
    for idx, url in enumerate(urls):
        thread = threading.Thread(target=fetch_url, args=(url, idx))
        thread.start()
        threads.append(thread)

    for thread in threads:
        thread.join()

    duration = time.time() - start_time
    print(f"전체 완료 시간: {duration:.2f}초")
    print("응답 데이터:")
    for idx, data in sorted(responses):
        print(f" - Thread {idx}: 제목 = {data['title']}")


if __name__ == "__main__":
    main()

"""
[Thread 0] 요청 시작: https://jsonplaceholder.typicode.com/posts/1
[Thread 1] 요청 시작: https://jsonplaceholder.typicode.com/posts/2
[Thread 3] 요청 시작: https://jsonplaceholder.typicode.com/posts/4
[Thread 4] 요청 시작: https://jsonplaceholder.typicode.com/posts/5
[Thread 2] 요청 시작: https://jsonplaceholder.typicode.com/posts/3
[Thread 2] 응답 완료
[Thread 4] 응답 완료
[Thread 3] 응답 완료
[Thread 1] 응답 완료
[Thread 0] 응답 완료
전체 완료 시간: 0.12초
응답 데이터:
 - Thread 0: 제목 = sunt aut facere repellat provident occaecati excepturi optio reprehenderit
 - Thread 1: 제목 = qui est esse
 - Thread 2: 제목 = ea molestias quasi exercitationem repellat qui ipsa sit aut
 - Thread 3: 제목 = eum et est occaecati
 - Thread 4: 제목 = nesciunt quas odio
"""
