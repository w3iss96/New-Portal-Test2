Команды в Shell.
1. Создайте авторов (свяжите с пользователями)
from news.models import Author


author1 = Author.objects.create(user=user1)
author2 = Author.objects.create(user=user2)

2. Создайте категории
from news.models import Category

cat1 = Category.objects.create(name='IT')
cat2 = Category.objects.create(name='Спорт')
cat3 = Category.objects.create(name='Политика')
cat4 = Category.objects.create(name='Образование')

3. Создайте посты (2 статьи, 1 новость)
from news.models import Post

post1 = Post.objects.create(
    author=author1,
    post_type=Post.ARTICLE,
    title='Искусственный интеллект в 2025',
    content='Текст статьи про ИИ: как нейросети меняют мир. Это длинный текст, который демонстрирует работу метода preview().'
)

post2 = Post.objects.create(
    author=author1,
    post_type=Post.ARTICLE,
    title='Квантовые компьютеры: будущее уже здесь',
    content='Квантовые вычисления открывают новые горизонты для науки. Это ещё одна статья для тестирования.'
)

post3 = Post.objects.create(
    author=author2,
    post_type=Post.NEWS,
    title='Победа сборной на чемпионате мира',
    content='Сборная России по футболу выиграла чемпионат мира! Это историческая победа.'
)

4. Привяжите категории к постам
from news.models import PostCategory

# Пост 1: Технологии + Политика
PostCategory.objects.create(post=post1, category=cat1)
PostCategory.objects.create(post=post1, category=cat3)

# Пост 2: Технологии
PostCategory.objects.create(post=post2, category=cat1)

# Пост 3: Спорт
PostCategory.objects.create(post=post3, category=cat2)

5. Создайте комментарии (4+)
from news.models import Comment


Comment.objects.create(
    post=post1,
    user=user2,
    content='Очень интересно! Жду продолжения.'
)

Comment.objects.create(
    post=post2,
    user=user1,
    content='Хочу узнать больше о квантовых вычислениях!'
)

Comment.objects.create(
    post=post3,
    user=user2,
    content='Молодцы, ребята! Так держать!'
)

Comment.objects.create(
    post=post1,
    user=user1,
    content='Спасибо за статью. Всё чётко и по делу.'
)

6. Поставьте лайки/дизлайки
# Лайкаем пост 1 дважды
post1.like()
post1.like()

# Дизлайкаем комментарий к посту 1
comment1 = Comment.objects.filter(post=post1).first()
comment1.dislike()

7. Обновите рейтинги авторов
author1.update_rating()
author2.update_rating()

8. Выведите лучшего автора
best_author = Author.objects.order_by('-rating').first()
print(
    f"Лучший автор: {best_author.user.username}\n"
    f"Рейтинг: {best_author.rating}"
)

9. Выведите лучшую статью
best_post = Post.objects.order_by('-rating').first()
print(
    f"Заголовок: {best_post.title}\n"
    f"Дата: {best_post.created_at}\n"
    f"Автор: {best_post.author.user.username}\n"
    f"Рейтинг: {best_post.rating}\n"
    f"Превью: {best_post.preview()}"
)

10. Выведите комментарии к лучшей статье
print("Комментарии к лучшей статье:")
for comment in best_post.comments.all():
    print(
        f"Дата: {comment.created_at}\n"
        f"Пользователь: {comment.user.username}\n"
        f"Рейтинг: {comment.rating}\n"
        f"Текст: {comment.content}\n"
        "---"
    )