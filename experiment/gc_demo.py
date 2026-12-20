import gc
import weakref

class Node:
    def __init__(self, name):
        self.name = name
        self.next = None

# 1. Два узла, ссылающиеся друг на друга по кругу
a = Node('A')
b = Node('B')
a.next = b
b.next = a

# слабая ссылка — не мешает удалить объект
wa = weakref.ref(a)
wb = weakref.ref(b)

print('до удаления: wa() =', wa() is not None, ', wb() =', wb() is not None)

# 2. Убираем все обычные ссылки на узлы
del a, b

print('после del:   wa() =', wa() is not None, ', wb() =', wb() is not None)

# 3. Отключаем сборщик циклов, чтобы увидеть, что подсчёт ссылок не справится
gc.disable()
print('gc выключен; пробуем собрать...')
gc.collect()  # при выключенном gc.collect() всё равно работает, но до него проверим
print('после gc.collect(): wa() =', wa() is not None, ', wb() =', wb() is not None)

# 4. Включаем обратно и собираем
gc.enable()
gc.collect()
print('после включения и collect: wa() =', wa() is not None, ', wb() =', wb() is not None)