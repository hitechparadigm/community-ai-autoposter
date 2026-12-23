# Evaluation results

2026-12-23 · model `claude-sonnet-5-5` · prompts `b61d8b37` · 4/4 posts written · 0/0 bad sources held back · **0/4 passed every check** · 41 Claude calls · $0.61 ($0.152 per post)

| Check | Pass rate |
| --- | --- |
| facts | 100% |
| glossary | 100% |
| people | 100% |
| names_kept | 100% |
| language | 100% |
| form | 100% |
| reviewer | 100% |
| grounded | 100% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 4.25 |
| language | 4.00 |
| usefulness | 3.25 |
| headline | 3.75 |
| story | 3.00 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/3 |
| quebec-museum | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |

## Details

### rcmp-deepfake

**Шахраї з дипфейками виманили в жителів Метро-Ванкувера 2,3 млн доларів**

Цього року 85 мешканців Метро-Ванкувера повідомили, що втратили через такі шахрайства 2,3 млн доларів. Шахраї використовують дипфейк: у відеодзвінках штучний інтелект підміняє їм обличчя та голос, тож вони виглядають і звучать як реальні люди.

Про це попередила Канадська королівська кінна поліція (RCMP). Здебільшого шахрай знайомиться з людиною в застосунку для знайомств або в соцмережах. Потім він влаштовує короткі відеодзвінки, і підроблена особа здається переконливою.

«Дзвінки виглядають справжніми, і саме тому такі шахрайства так добре працюють», — сказала сержантка Прія Сандху з відділу фінансових злочинів RCMP у Сурреї. За її словами, коли довіра вже є, починаються прохання про гроші. Шахраї посилаються на термінове лікування, заблокований банківський рахунок або вигідні інвестиції.

Поліція радить насторожитися, якщо:
— співрозмовник не може зустрітися наживо;
— дзвінок раптово обривається, коли попросити повернути голову;
— від вас просять криптовалюту або подарункові картки.

Хто вже переказав гроші, має негайно звернутися до свого банку. Також треба повідомити місцеву поліцію та Канадський антишахрайський центр (Canadian Anti-Fraud Centre).

Judge: 1) The key framing, romance scams, is missing from the headline and lede. The lede says "такі шахрайства" with nothing earlier to refer to, and "романтичні" never appears. 2) «Термінове лікування» slightly narrows "medical emergency", which is a minor shift. 3) The headline «Шахраї з дипфейками виманили в жителів…» is a bit compressed and awkward. It does not say who is being deceived or how, and it lacks the romance and dating angle. 4) The English name in brackets after "Канадський антишахрайський центр" is unnecessary. 5) Some phrasing is stiff, e.g. «підроблена особа здається переконливою» and «підмінює їм обличчя». 6) The lede opens on figures and only names the RCMP in the second paragraph. The quote is placed well, and the post ends with practical advice, which is fine.

### statcan-population

**Кількість тимчасових резидентів у Канаді за квартал скоротилася на 65 тисяч**

Населення Канади в третьому кварталі зросло лише на 0,2 %, повідомило в середу Статистичне управління Канади (Statistics Canada). Так повільно за цей період країна не росла з 2020 року. Станом на 1 жовтня в Канаді жили 41,7 млн людей.

Майже весь приріст дали нові постійні резиденти, тобто люди, які отримали постійне резидентство (PR). Тимчасових резидентів, до яких належать міжнародні студенти та іноземні працівники, поменшало на 65 тисяч.

Цей спад стався після рішень федерального уряду за останні два роки. Оттава обмежила кількість дозволів на навчання і змінила правила тимчасових програм для працівників. Уряд хоче, щоб тимчасові резиденти становили меншу частку населення.

Економісти зазначають, що повільніше зростання має послабити тиск на ціни оренди у великих містах. Водночас через нього може побільшати нестача працівників в охороні здоров'я та будівництві.

У провінціях ситуація різна. Найшвидше зросла Альберта — на 0,5 %. В Онтаріо і Британській Колумбії приріст був меншим за 0,1 %.

Judge: Accuracy: mostly faithful. Minor issues: "Так повільно за цей період країна не росла з 2020 року" is slightly ambiguous, because the source says slowest for the third quarter since 2020. "Через нього" is loosely tied to the source. "Поменшало" and "побільшати" are slightly colloquial. "Оттава" is better spelled "Оттава" and is used as a metonym, which is fine. Glossary: the term is used, but "постійне резидентство (PR)" is introduced in an explanatory clause ("тобто люди, які отримали...") rather than woven in naturally, and it is awkward. "Statistics Canada" is correctly given in brackets. Language: mostly natural, but there are some calques ("дали приріст", "спад стався після рішень"). Usefulness: it doesn't say why this matters to Ukrainians in Canada, who are often temporary residents (students, workers on CUAET or work permits). It has no practical angle or what's next. Headline: a single clear fact, but it is dry and not about people. It misses the main number (0.2%). Story: a correct retelling in the source's order, with a flat lede and no quote. The ending on provinces is a loose detail, not what's next. It doesn't connect the news to its readers.

### akwesasne-policing

**На річці й трасах навколо Аквесасне з'являться спільні патрулі поліції**

Рада могавків Аквесасне та Провінційна поліція Онтаріо (OPP) підписали п'ятирічну угоду на 12 млн доларів. Про це в понеділок повідомила рада. Тепер поліціянти разом патрулюватимуть річку й траси навколо громади.

Аквесасне розташоване на кордоні Онтаріо, Квебеку і штату Нью-Йорк. На патрулювання виїжджатимуть Поліцейська служба могавків Аквесасне та OPP. За словами OPP, вони стежитимуть насамперед за контрабандою, а влітку — за безпекою на воді.

Частину грошей витратять на нову будівлю поліції на острові Корнуолл. Ще за ці кошти навчатимуть вісьмох нових поліцейських.

Велика вождиня Лора Бенедикт каже, що угода визнає важливу річ: на виклики в громаді першими приїжджають саме поліцейські могавків. За її словами, вони знають ці води й ці родини, а тепер матимуть ресурси, щоб добре виконувати свою роботу.

Judge: Facts match the source; glossary names are used correctly. Language: a few stiff or vague spots ("На патрулювання виїжджатимуть Поліцейська служба…", "Тепер поліціянти разом…" without saying who; "Ще за ці кошти навчатимуть"). The quote is paraphrased and loses the direct voice of the chief. The lede is generic and doesn't open with the money, the number of new officers or a concrete change. The post ends on a paraphrase, not on what happens next, and the source gives no next step. It also never says why this matters to Ukrainian readers, which is fine because that would be dishonest here, but it leaves the post flat. The headline is natural but doesn't mention the agreement or the amount, and "поліції" is a bit redundant.

### quebec-museum

**Музей сучасного мистецтва Монреаля відкриється виставкою художниці з Харкова**

Перша виставка в оновленому музеї присвячена Катерині Лисенко. Вона народилася в Харкові, а з 1998 року живе в Монреалі. Музей відкриється для відвідувачів у суботу, після чотирьох років реконструкції, яка коштувала 40 млн доларів.

Будівля біля Place des Arts стала просторішою: виставкові зали збільшили на 2000 квадратних метрів. З'явилися новий вхід з вулиці Сент-Катрін і тераса, на яку може безкоштовно зайти будь-хто. А першої неділі кожного місяця безкоштовним буде і вхід до музею.

На виставці — 60 робіт. Серед них серія великих полотен, які Лисенко написала після поїздки до рідного міста у 2023 році.

У четвер, на попередньому показі, художниця розповіла, чого прагнула. «Я хотіла, щоб люди бачили Харків як місто світла, студентів і музики, а не лише як місце з новин», — сказала вона.

Виставка триватиме до 12 квітня.

Judge: Accuracy: facts, numbers and quote match the source. Minor slips: "Сент-Катрін" is a reasonable transliteration, but "Place des Arts" is left in English. "Тераса, на яку може безкоштовно зайти будь-хто" is a fair reading of "free public terrace". The post never gives the museum's full name. It also doesn't say that the museum reopens "on Saturday" with no date, which matches the source.
Language: mostly natural. Small awkward spots: "розповіла, чого прагнула" is a bit stiff. "Будівля біля Place des Arts стала просторішою" is fine. "А першої неділі... безкоштовним буде і вхід" is fine.
Headline: one natural sentence with one fact. It has no private person's name, which follows the editorial rule. "Відкриється виставкою" is slightly odd, because the museum opens with an exhibition. The headline leaves out the renovation, which is the bigger news.
Usefulness: it gives practical details such as free Sunday admission and the end date. It doesn't say why this matters to Ukrainians in Canada, apart from the Kharkiv link, and it doesn't draw that link out. The lede is a flat retelling instead of a strong opening.
Story: it is a correct retelling in source order. The lede is not strong, because it opens with the exhibition instead of the reopening or the Kharkiv artist's perspective. The quote is placed well. The ending gives the exhibition end date, which is fine, but practical information is scattered.

