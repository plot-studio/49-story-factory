# Упаковка: собака Картошка

## Замер, 27.12.2026
| Что проверено | Что нашлось |
|---|---|
| Прежнее название «собака 10 лет тайно тренировала тебя» | не меньше девяти таких роликов, лучший 340 просмотров. Название закрыто |
| Обещание «огромный вес» | [Miko, 11,27 млн](https://www.youtube.com/watch?v=i6uMvou3VYI), [Descend Studio, 1,26 млн](https://www.youtube.com/watch?v=8yA_0hEFPw8), [Suddenly You, 960 тыс.](https://www.youtube.com/watch?v=y2B5NcQHyds), [TOI, 952 тыс.](https://www.youtube.com/watch?v=7_Wm84OxZ40), [Ésiciné, 683 тыс.](https://www.youtube.com/watch?v=kP51KoL63UM). Все вышли 5–9 декабря 2026 |
| Берёт ли вес у маленьких каналов | Descend Studio — 9 тыс. подписчиков, Ésiciné — 7 тыс., [Allen](https://www.youtube.com/watch?v=VaO4idQ1ZZ8) — 665 подписчиков и 164 тыс. просмотров за четыре дня |
| Собака, которая весит полтонны | по шести запросам на двух языках не найдена |

**Вывод.** Вес собирает миллионы на разных каналах, собака с таким весом свободна. Не доказано, что собака зацепит так же: у похожих роликов груз носит сам герой.

## Названия
| Название | Знаков | Вопрос зрителя |
|---|---|---|
| **What If Your DOG Secretly Weighed 1,000 POUNDS?** | 47 | как это — тайно? и кто её носит? |
| What If Nobody on Earth Could Lift Your DOG… Except YOU? | 56 | почему я могу? |
| What If You Carried a 1,000-Pound DOG for 10 YEARS… and Had NO Idea? | 68 | как можно не заметить? (длинно) |

**Выбрано первое.** По-русски: «Что, если твоя собака тайно весит полтонны?» Слово «тренировала» из названия убрано, его говорит первая фраза ролика.

## Обложка: снимаем эту
![](oblozhka-primer.jpg)

Это пример только расстановки: внешность мальчика и рисунок бери не отсюда, а из своего ролика. Нарисован кодом: `src/oblozhka/sobaka-1000.js` в репозитории `48-cartoon-craft`. Чистовую обложку рисует генератор изображений: повтори расстановку и смысл, а фактуру, свет, складки и лица сделай на уровне Histoire TOI. Порядок работы и разбор их обложек — `references/oblozhka.md` навыка `cartoon-craft`, сначала сделай там `git pull`.

**Смысл за секунду:** гора мышц не может сдвинуть собаку, а сонный подросток держит её одной рукой и ничего не замечает.

| Где | Что |
|---|---|
| Слева, треть кадра | Силач в жёлтой майке. Красный, зубы сжаты, жилы на лбу, пот. Откинулся назад и двумя руками тянет поводок |
| В центре | Картошка сидит у тебя на ладони. Красный жилет распахнут, на груди чёрный диск **1000 LB**. Смотрит прямо на зрителя, одна бровь выше, морда серьёзная |
| Справа, самый крупный | ты: огромный рыжий вихор, пластырь на носу, бирюзовая толстовка с оранжевой заплаткой. Глаза закрыты, огромный зевок. Рука с собакой расслаблена, вторая висит |
| Внизу | асфальт под тобой треснул. Под Силачом целый |
| Фон | солнечная городская площадь, размыт и бледнее героев |

- **Единственная надпись** — `1000 LB` на диске: жёлтые толстые буквы, чёрная обводка. Названия на обложке нет.
- **Поводок** натянут прямой линией от кулака до ошейника и ничем не закрыт.
- **Правый нижний угол** без важного: там плашка с длительностью.
- **Чего не должно быть:** толпы, стрелок, второго животного, темноты, твоего удивлённого лица, белой круглой головы и синей толстовки, как у Histoire TOI.

### Запрос для генератора
Приложи три картинки: лист своего героя, лист Картошки, `oblozhka-primer.jpg`. Диск проси пустым, `1000 LB` поставь шрифтом.

```
Use case: YouTube thumbnail, 16:9 cartoon illustration, readable at phone size.
Reference images: 1 — the boy, keep face, hair, band-aid and clothes exactly. 2 — the dog, keep exactly. 3 — layout only, redraw everything richer.
Scene: sunny old town square, cafe awning, cobblestones, deep perspective, softly blurred, paler than the characters.
Left third: a huge bald strongman with a brown moustache and a yellow tank top, face red, teeth clenched, forehead veins, sweat drops. He leans back with his whole body and pulls a blue leash with both hands. The leash is one straight tight line to the dog's collar.
Center: a small grey schnauzer with huge white eyebrows and beard, open red vest, a big black iron weight disc on the chest, blank. The dog sits on the boy's open palm, looks straight at the viewer, one eyebrow up, completely serious.
Right, the largest figure: the boy with a big swooping bright orange quiff, beige band-aid across the nose, teal hoodie with one cream chest stripe and a small orange stitched patch, eyes closed, enormous sleepy yawn, body relaxed, holds the dog on one palm as if it weighs nothing.
Ground: asphalt cracked under the boy's shoes with small flying stones, intact under the strongman.
Style: thick dark outline, soft volume shading, glossy highlights, rim light, fabric folds, saturated pure colors.
Avoid: letters, numbers, logos, crowd, arrows, second animal, dark mood, extra fingers, surprised boy, white ball-shaped heads, blue hoodies.
```

### Три обложки для сравнения
YouTube сам сравнит до трёх обложек. Сделай `cover.jpg` и обе запасные из списка ниже, каждую до того же блеска: `cover-2.jpg`, `cover-3.jpg`.

### На что равняться
Смотри расстановку, лица и цвет. Рисунок и героев не копируй.

| Обложка | Что взять |
|---|---|
| [«Бабушка»](https://www.youtube.com/watch?v=Pzto4sN0fkM) | зевок рядом с невозможным весом, число на самом предмете, зритель знает больше героя |
| [«Скорость»](https://www.youtube.com/watch?v=uwikhFykXXQ) | двое с противоположными лицами, спор двух чисел |
| [«Мама»](https://www.youtube.com/watch?v=iXuoXLEKPcY) | то же дело: одному невозможно, другому скучно |
| [лист 15 навыка](https://github.com/plot-studio/48-cartoon-craft/blob/main/docs/design/raskadrovki/15.jpg) | четыре схемы обложек, нарисованные кодом |

### Приёмка обложки
1. 1920×1080, `cover.jpg`. Для загрузки копия `cover-1280.jpg`, 1280×720, до 2 МБ.
2. Уменьши до 168×94. За секунду видно: кто тянет, кто зевает, что висит на собаке. Число читается.
3. Поставь рядом с тремя обложками из таблицы. Твоя видна первой.
4. Руки целые, пальцы держат, собака не висит в воздухе.

### Две запасные обложки
- **Лестница.** Ты несёшь собаку вверх, под каждым шагом проваливается ступенька, мама внизу спокойно подставляет ведро под обломки.
- **Было и стало.** Слева `DAY 1`: малыш двумя руками еле держит щенка, на диске 5 LB. Справа `10 YEARS`: та же собака на одной ладони, 1000 LB, под тобой треснул пол.

## Описание
What if the heaviest thing in your house was a very small dog?

You're five when you pick Potato at the shelter. He doesn't do tricks. He doesn't do kisses. And he won't walk up the stairs, so every night you carry him. Every night, he's a little bit heavier. You think he's just big-boned.

#whatif #animation #story

## Правила выпуска
- В день выхода повторить шесть поисков: собака и вес, на английском и французском.
- Просмотры первого ролика предсказать нельзя.
