# usuarios = [
#     {"nome": "Bonieky", "idade": 90},
#     {"nome": "Pedro", "idade": 20},
# ]

# for usuario in usuarios:
#     print(f"{usuario["nome"]} tem {usuario["idade"]} anos.")

posts = [
    {"title": "Título do primeiro post", "author": "Bonieky" },
    {"title": "Título 2", "author": "Pedro"},
    {"title": "Aprenda o abc", "author": "Ana"},
]

for post in posts: 
    print(post["title"])
    print(f"Autor: {post["author"]}")
    print("-------")