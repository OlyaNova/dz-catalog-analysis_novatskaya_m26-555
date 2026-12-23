import math

movies = [
    {"title": "The Dune Chronicles", "year": 2021, "genres": {"sci-fi", "drama"},
     "rating": 8.6, "duration_min": 155, "actors": ["T. Chalamet", "R. Ferguson", "O. Isaac"]},
    {"title": "Kitchen Stories", "year": 2019, "genres": {"comedy", "drama"},
     "rating": 7.1, "duration_min": 98, "actors": ["A. Novak", "M. Ferguson"]},
    {"title": "silent hours", "year": 2016, "genres": {"thriller", "drama"},
     "rating": 6.4, "duration_min": 112, "actors": ["J. Bloom", "K. Lee"]},
    {"title": "Comet Racers", "year": 2023, "genres": {"sci-fi", "action"},
     "rating": 5.9, "duration_min": 101, "actors": ["O. Isaac", "P. Diaz"]},
    {"title": "The Last Bakery", "year": 2014, "genres": {"comedy"},
     "rating": 7.8, "duration_min": 89, "actors": ["A. Novak", "T. Chalamet"]},
    {"title": "midnight in oslo", "year": 2020, "genres": {"thriller", "mystery"},
     "rating": 8.9, "duration_min": 124, "actors": ["K. Lee", "R. Ferguson"]},
    {"title": "Garden of Static", "year": 2022, "genres": {"drama"},
     "rating": 4.8, "duration_min": 137, "actors": ["P. Diaz", "J. Bloom"]},
    {"title": "The Quiet Algorithm", "year": 2024, "genres": {"sci-fi", "drama"},
     "rating": 9.2, "duration_min": 118, "actors": ["M. Ferguson", "O. Isaac"]},
    {"title": "Two Left Shoes", "year": 2011, "genres": {"comedy"},
     "rating": 6.0, "duration_min": 95, "actors": ["A. Novak", "K. Lee"]},
    {"title": "Red Harbor", "year": 2018, "genres": {"action", "thriller"},
     "rating": 7.3, "duration_min": 129, "actors": ["P. Diaz", "T. Chalamet"]},
]

def average_rating(movies: list[dict]) -> float:
    ''' Функция возвращает среднюю оценку по каталогу, округленную до одного знака  '''

    avg_rat = sum([i['rating'] for i in movies])/len(movies)
    return round(avg_rat, 1)

def catalog_age_stats(movies: list[dict], current_year=2026) -> tuple[int, int, int]:
    '''Функция возвращает кортеж (самый старый фильм в годах, самый новый фильм в годах, среднее),
     где среднее округлено вверх до целого'''
    
    min_age = current_year - max([i['year'] for i in movies])
    max_age = current_year - min([i['year'] for i in movies])
    avg_age = math.ceil(current_year - sum([i['year'] for i in movies])/len(movies)) 
    return (max_age, min_age, avg_age)

def duration_in_hours(minutes: int) -> str:
    '''Функция переводит минуты в формат "2ч 35м", 
    используя целочисленное деление и остаток от деления.'''

    hours = minutes // 60
    minut = minutes % 60
    return f'{hours}ч {minut}м'
    
def rating_tier(rating: float) -> str:
    '''функция, которая по оценке возвращает категорию: "шедевр" (≥9), 
    "хорошо" (7–8.9), "средне" (5–6.9), "слабо" (<5).'''

    if rating >= 7: 
        result = 'шедевр' if rating >= 9 else 'хорошо'
    elif rating < 7:
        result = 'средне' if rating >= 5 else 'слабо'
    return result

def decade_label(year: int) -> str:
    '''функция, которая через оператор match возвращает метку "новые" (после 2020),
    "недавние" (2015–2020) или "старые" (раньше 2015).'''

    match year:
        case _ if year > 2020:
            return 'новые'
        case _ if year <= 2020 and year >= 2015:
            return 'недавние'
        case _ if year < 2015:
            return 'старые'

def count_long_movies(movies: list[dict], threshold: int = 120) -> int:
    ''' функция, которая через for с накопительной переменной считает количество фильмов длиннее threshold минут.'''

    count = 0 
    for i in movies:
        if i['duration_min'] > threshold:
            count += 1
    return count

def normalize_title(title: str) -> str:
    '''функция, которая приводит строку к формату Title case'''

    word = title.split()
    str_upper = [i[0].upper() + i[1:] for i in word]
    return ' '.join(str_upper)

def make_slug(title: str) -> str:
    '''функция, которая превращает название в слаг'''

    return title.lower().replace(' ', '-')

def format_report_line(movie: dict) -> str:
    '''возвращающет единую строку с описанием фильма'''

    return (f'\t"{normalize_title(movie['title'])}" ({movie['year']}) - {movie['rating']}/10, '
            f'{duration_in_hours(movie['duration_min'])}, жанры: {', '.join(sorted(movie['genres']))}'
)

def titles_sorted_by_rating(movies: list[dict]) -> list:
    ''' возвращает список названий фильмов отсортировонных по убыванию'''

    sort_by_rating = sorted(movies, key=lambda x: x['rating'], reverse=True)
    return [i['title'] for i in sort_by_rating]

def top_n_by_rating(movies: list[dict], n: int = 3) -> list[tuple[str, float]]:
    ''' возвращает список из n кортежей - топ по рейтингу'''
    
    sort_by_rating = sorted(movies, key=lambda x: x['rating'], reverse =True)[:n]
    return [(i['title'], i['rating']) for i in sort_by_rating]

def count_by_genre(movies: list[dict]) -> dict:
    '''функция возвращает словарь {жанр: кол-во фильмов}'''

    counts = {}
    for i in movies:
        for x in i['genres']:
            counts[x] = counts.get(x, 0) + 1
    return counts

def actor_filmography(movies: list[dict]) -> dict:
    '''функция возвращает словарь {актер: список фильмов}'''

    actor = {}
    for i in movies:
        for x in i['actors']:
            actor.setdefault(x,[]).append(i['title'])
    return actor

def all_genres(movies: list[dict]) -> set:
    '''возвращает множество всех уникальных жанров каталога'''

    all_genr = set()
    for i in movies:
        all_genr.update(i['genres'])
    return all_genr

def common_actors(movie1: dict, movie2: dict) -> set:
    '''множество актеров, снимавшихся в обоих фильмах'''
    return set(movie1['actors']) & set(movie2['actors'])

def genres_only_in_one(movies_a, movies_b):
    ''' возвращает жанры, встречающиеся в movies_a, но не встречающиеся в movies_b'''
    return all_genres(movies_a) - all_genres(movies_b)

def iter_high_rated(movies: list[dict], min_rating: float=8.0):
    '''функция отдает фильмы с рейтингом не ниже min_rating'''

    for i in movies:
        if i['rating'] >= min_rating:
            yield i

def build_report(movies: list[dict]) -> str:
    top_titles = [i for i, rat in top_n_by_rating(movies)]
    movies_by_title = {i['title']: i for i in movies}
    top = '\n'.join(format_report_line(movies_by_title[i]) for i in top_titles)

    genres = '\n'.join(f'\t{i} - {count}' for i, count in 
                         sorted(count_by_genre(movies).items(),
                                 key=lambda x: x[1],
                                   reverse = True))
    
    all_genr = ', '.join(sorted(all_genres(movies)))

    return (f'ОТЧЕТ ПО КАТАЛОГУ\n'
            f'Средний рейтинг: {average_rating(movies)}\n'
            f'Средний возраст фильмов: {catalog_age_stats(movies, 2026)[2]} лет\n\n'
            f'Топ-3 фильма:\n'
            f'{top}\n\n'
            f'Фильмов по жанрам:\n'
            f'{genres}\n\n'
            f'Все жанры каталога: {all_genr}'    
            )

if __name__ == "__main__":
    print(build_report(movies))
    # for movie in iter_high_rated(movies):
    #     print(format_report_line(movie))

    # print(sum(m["duration_min"] for m in movies if m["rating"] > 7))

    # good_movies = {i['title']: i['rating'] for i in movies if average_rating(movies) < i['rating']}
    # print(good_movies)

    # for i in movies:
    #     if 'comedy' in i['genres']:
    #         continue
    #     print(i['title'])

    # k = 0 
    # while k < len(movies):
    #     if movies[k]['rating'] > 9:
    #         print(movies[k]['title'])
    #         break
    #     k += 1
    # else:
    #     print('Шедевров не найдено')

    # print(all_genres(movies))
    # print(common_actors(movies[0], movies[3]))
    # print(genres_only_in_one(movies[5:6], movies[:5]))
    #print(count_by_genre(movies))
    # print(actor_filmography(movies))
    # print(titles_sorted_by_rating(movies))
    # print(top_n_by_rating(movies))
    # print(normalize_title('silent hours'))
    # print(make_slug('Silent Hours'))
    # print(format_report_line(movies[7]))
    # print(catalog_age_stats(movies))
    # print(average_rating(movies))
    # print(duration_in_hours(152))
    # print(rating_tier(11))
    # print(decade_label(2014))
    # print(count_long_movies(movies, 120))