# Evaluation results

2026-12-06 · model `claude-sonnet-5-5` · prompts `a913d4e6` · 12/12 posts written · 1/1 bad sources held back · **3/13 passed every check** · 136 Claude calls · $1.82 ($0.151 per post)

| Check | Pass rate |
| --- | --- |
| facts | 92% |
| glossary | 100% |
| people | 100% |
| names_kept | 100% |
| language | 100% |
| form | 100% |
| reviewer | 100% |
| grounded | 100% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 4.17 |
| language | 4.08 |
| usefulness | 3.67 |
| headline | 3.25 |
| story | 3.42 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ucc-mentorship | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| ircc-cuaet-pr | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 3/4/3 |
| quebec-museum | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| cra-ccb-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/5/4 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| guard-wrong-source | ✅ guard: held back | | | | | | | | |
| region-quebec-story | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| headline-key-idea | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |

## Details

### min-wage-mb

**Манітоба піднімає мінімалку до $16,50 через дорожчі продукти й оренду**

Мінімальна оплата праці в Манітобі зросте на 65 центів — до 16,50 долара за годину. Нова ставка почне діяти 1 жовтня, про це уряд провінції оголосив у вівторок.

Підвищення прив'язане до рівня інфляції в провінції: цього вимагає закон, ухвалений 2023 року. За словами міністра праці Манітоби Деніела Моро (Daniel Moreau), мінімальну зарплату отримують близько 40 тисяч працівників, здебільшого в роздрібній торгівлі та закладах харчування.

«Родини досі відчувають, скільки коштують продукти й оренда житла, а це коригування зберігає відповідність зарплат цінам», — сказав Моро на пресконференції у Вінніпезі.

Торгові палати Манітоби (Manitoba Chambers of Commerce) зазначили, що малий бізнес покриє ці витрати, але попросили уряд у наступні роки попереджати роботодавців завчасніше. За словами представників палат, багато їхніх членів і так платять більше за мінімальну ставку, щоб залучити працівників.

З 1 жовтня роботодавці мають оплачувати за новою ставкою всі відпрацьовані години, зокрема студентам і тим, хто працює неповний день. Ставка в Манітобі лишається нижчою, ніж у Британській Колумбії, але вищою, ніж у Саскачевані.

Judge: Accuracy: facts, numbers and dates match. Small slips: the headline gives the cause as "дорожчі продукти й оренда", which is the minister's rationale, while the source says the increase is tied to inflation by law. "Торгові палати" and "представників палат" are plural, but the source names one group, the Manitoba Chambers of Commerce. Language: mostly natural. "Пресконференція" should be "прес-конференція". "Коригування зберігає відповідність зарплат цінам" is a stiff calque of "keeps wages in step with prices". "Платять більше за мінімальну ставку" is awkward and should be "вище мінімальної ставки". Headline: it is a correct summary but flat, since it carries no tension (small business asking for more notice) and no human angle. It does fit within 12 words. Story: the lede is a plain restatement of the announcement. It does not say why this matters to Ukrainian newcomers in Manitoba. The employer reaction is buried. It ends on a comparison with other provinces, not on what is next. The order is clear and the key quote is kept, but this is a correct retelling and nothing more.

### rcmp-deepfake

**Фальшивий коханий на відео: 85 жителів Метро-Ванкувера втратили $2,3 млн через ШІ-шахраїв**

Навіть відеозв'язок уже не гарантує, що людина, в яку ви закохуєтеся, справжня. Канадська королівська кінна поліція (RCMP) повідомила, що цього року 85 мешканців Метро-Ванкувера втратили через романтичні шахрайства загалом 2,3 млн доларів. Шахраї використовують згенероване штучним інтелектом відео, щоб видавати себе за реальних людей.

Здебільшого злочинці знайомляться з жертвою в застосунку для побачень або в соцмережах. Потім вони влаштовують короткі відеодзвінки, де підроблені обличчя й голос роблять вигадану особу переконливою.

«Дзвінки виглядають справжніми, і саме тому такі шахрайства настільки ефективні», — каже сержантка підрозділу фінансових злочинів RCMP у Сарреї (Surrey) Прія Сандху (Priya Sandhu). Коли довіра з'являється, жертву просять про гроші: на термінове лікування, через заблокований банківський рахунок або для вигідного вкладення.

Поліція називає такі тривожні ознаки:
— співрозмовник не може зустрітися наживо;
— дзвінок раптово обривається, коли його просять повернути голову;
— від вас вимагають криптовалюту або подарункові картки.

Якщо ви вже переказали гроші, негайно зверніться до банку. Потім повідомте місцеву поліцію та Канадський антишахрайський центр (Canadian Anti-Fraud Centre).

Judge: Accuracy: the facts match the source. The one slip is "вигідного вкладення" for "investment opportunity", which adds a "profitable" claim the source doesn't make. "На термінове лікування" is a slight stretch of "medical emergency". "Сержантка" is fine.

Language: mostly natural. "Фальшивий коханий" is a bit odd. "Коли довіра з'являється" is slightly clumsy. "Вигадану особу" is acceptable. "Антишахрайський центр" is an acceptable rendering of the official name.

Headline: 17 words or more is not the issue, but it is long. It has about 13 words, so it exceeds the 12-word limit. It is also number-heavy and neutral rather than showing the human stakes. The "ШІ-шахраї" wording is fine.

Story: the lede opens with a general statement and then the numbers, which is decent. The quote is placed well. The ending is practical advice but has no "what's next". The post has no "Що можна зробити" heading, though the advice is in the text. Nothing is invented. The glossary form for RCMP is used correctly.

### ucc-mentorship

**120 волонтерів допоможуть новоприбулим українцям в Едмонтоні освоїтися в Канаді**

Українці, які приїхали до Канади за програмою CUAET, тепер можуть отримати в Едмонтоні наставника, що допоможе освоїтися. Провінційна рада Конгресу українців Канади (Ukrainian Canadian Congress, КУК) в Альберті запустила програму наставництва зі 120 волонтерами.

Наставники — здебільшого українці Канади, які працюють у кваліфікованих робітничих професіях, медицині та інженерії. Кожен зустрічається зі своїм підопічним щонайменше двічі на місяць упродовж пів року. Вони допомагають шукати роботу, визнавати кваліфікацію, орендувати житло та заповнювати державні форми.

Координаторка програми Галина Мороз (Halyna Moroz) каже: «Багато хто приїхав із міцними навичками, але не знає, як тут усе працює, а їм ніхто цього не пояснює. Наставник економить місяці спроб і помилок».

Програму фінансує Prairie Bridges Foundation — приватний фонд із Калгарі. Він зобов'язався виділити 250 тисяч доларів упродовж двох років.

Заявки від новоприбулих і від охочих стати наставниками приймають до 15 січня. Наступного року рада планує поширити програму на Калгарі, якщо вистачить коштів.

Judge: Facts match the source (120 mentors, twice a month for six months, $250,000 over two years, January 15 deadline, Calgary expansion). Problems: (1) The glossary name is not in the required form: "Конгрес українців Канади (КУК)" became "Конгресу ... (Ukrainian Canadian Congress, КУК)", with an English name added in the parentheses. (2) "державні форми" is a calque of "government forms"; "формуляри" or "документи" would be more natural. (3) The headline is a correct but flat summary. It gives no tension or stakes, such as skilled newcomers who don't know how things work. It also doesn't say who runs the program. (4) The story is a straight retelling. The lede is a number and a program launch, not the newcomers' problem. The strongest quote comes after the mechanics. (5) Readers get no practical next step beyond the deadline, for example where to apply. The source doesn't give that, so the post doesn't say it either, but it makes the post less useful. (6) The funder's name is left in Latin letters with only a short description. That is acceptable.

### ircc-cuaet-pr

**Канада відкриває українцям шлях до PR, але Конгрес вважає ліміт замалим**

Канада 2 березня відкриє новий шлях до постійного резидентства (PR) для українців, які приїхали за програмою CUAET, але прийме щонайбільше 10 000 заяв. З 2022 року за цією програмою до країни прибули понад 300 000 українців.

Конгрес українців Канади (Ukrainian Canadian Congress, КУК) привітав рішення, проте вважає ліміт замалим. За даними організації, десятки тисяч людей досі мають тимчасовий статус.

Про новий шлях у четвер повідомило міністерство імміграції, біженців і громадянства Канади (IRCC). Подати заяву зможуть ті, хто має щонайменше рік досвіду роботи на повний робочий день у Канаді. Цей досвід потрібно здобути вже після приїзду за програмою CUAET. Крім того, потрібен результат мовного тесту не нижче CLB 5 з англійської або NCLC 5 з французької.

Членів родини, які перебувають у Канаді, можна включити до однієї заяви.

Окреме правило стосується Квебеку, який проводить власний відбір. Хто подає заяву поза межами провінції, мусить також планувати жити поза її межами.

Посібник для заявників і перелік необхідних документів міністерство імміграції Канади опублікує за два тижні до початку прийому заяв.

Judge: Facts match the source (date, 10,000 cap, 300,000 arrivals, work and language requirements, Quebec rule, guide published two weeks before opening). Headline: it has the tension (pathway vs. cap) and is 11 words, but "Конгрес" is bare and unclear to readers, and "PR" is jargon. It also says "українцям" generally, when the pathway is only for those who came under CUAET, so it is a little too broad. Glossary: the Congress is given as "Ukrainian Canadian Congress, КУК", which adds the English name where the glossary form is "Конгрес українців Канади (КУК)", a minor deviation. Language is mostly natural. "мусить" and "замалим" are slightly colloquial, and "Хто подає заяву поза межами провінції, мусить також планувати жити поза її межами" is a little clumsy. Story: the lede has the date and cap, and the post ends on what's next (the guide). It has no quote, and the "who qualifies" details are spread across paragraphs. The Quebec wording is a bit unclear about who is affected. It is a solid retelling but not quite ready to run as is.

### statcan-population

**Канада скорочує тимчасових резидентів: тиск на оренду послабиться, нестача кадрів може посилитися**

У третьому кварталі кількість непостійних резидентів у Канаді скоротилася на 65 тисяч. Серед них — міжнародні студенти й тимчасові іноземні працівники. Населення країни за цей час зросло лише на 0,2 %. Це найповільніше зростання для третього кварталу від 2020 року, повідомило в середу Статистичне управління Канади (Statistics Canada). Станом на 1 жовтня в країні налічувалося 41,7 млн мешканців.

Приріст майже повністю забезпечили люди, які отримали постійне резидентство (PR).

Скорочення настало після обмежень, які федеральний уряд оголошував протягом останніх двох років: Оттава встановила ліміти на видачу дозволів на навчання та змінила програми тимчасової праці. Уряд заявляв, що хоче зменшити частку тимчасових резидентів серед населення.

Економісти бачать у цьому і плюси, і ризики. Повільніше зростання населення має послабити тиск на ціни оренди у великих містах. Проте воно може загострити нестачу працівників в охороні здоров'я та будівництві.

Найшвидше з-поміж провінцій зростала Альберта — на 0,5 %. В Онтаріо та Британській Колумбії приріст не сягнув і 0,1 %.

Judge: Accuracy: the facts match the source. The headline states as certain that rent pressure "послабиться", but the source only has economists saying slower growth "would ease" it. "Лише 0,2 %" adds a mild editorial tone. "Канада скорочує тимчасових резидентів" is a loose paraphrase of the policy effect.
Language: "від 2020 року" should be "з 2020 року". "Скорочення настало" is awkward. "Тиск на ціни оренди" is slightly clumsy. Otherwise the Ukrainian is natural and the glossary names are used correctly.
Headline: it is exactly 12 words and gives both sides of the tension. It is still a generic list of consequences, with no number and no people. It does not mention the 65,000 drop or the slowest growth since 2020, which are the news.
Story: the lede mixes the 65,000 drop with the 0.2% growth, so the order is muddled. There is no quote and no "what's next". The text ends on a provincial detail instead of what to expect. It never says why this matters to Ukrainians in Canada, and the source does not support doing so. Basically a correct retelling, not a finished newsroom piece.
Usefulness: it is clear and has no padding, but it gives no concrete angle for the audience.

### akwesasne-policing

**Поліція могавків Аквесасне отримає 12 млн доларів і новий відділок**

Рада могавків Аквесасне (Mohawk Council of Akwesasne) і Провінційна поліція Онтаріо (OPP) підписали п'ятирічну угоду на 12 млн доларів. Про це рада повідомила в понеділок. Гроші підуть на новий відділок поліції на острові Корнвол (Cornwall Island) і навчання восьми нових поліцейських.

Спільні патрулі на річці та автошляхах поблизу громади проводитимуть Поліцейська служба могавків Аквесасне (Akwesasne Mohawk Police Service) і OPP. Громада розташована на межі Онтаріо, Квебеку та штату Нью-Йорк.

Головна вождиня Лора Бенедікт (Laura Benedict) наголосила, що угода визнає: саме поліцейські-могавки першими реагують на виклики в громаді. «Наші офіцери знають ці води й ці родини. Ця угода дає їм ресурси, щоб виконувати свою роботу», — сказала вона.

В OPP повідомили, що влітку спільні патрулі зосередяться на боротьбі з контрабандою та безпеці на воді.

Judge: Accuracy: the source says "Cornwall Island", and the post renders it «острів Корнвол». That is acceptable, but «Корнвол» is a nonstandard transliteration; «Корнуолл» is the usual form. The source says the money will "pay for" the station and training, and the post says «підуть на», which is fine. The post says Benedict stressed that the deal "recognizes that Mohawk police are first responders". The source says "the Mohawk police are the first responders in the community", and the post matches this. The post says the joint patrols are on the "river", but the source says "the river and the highways", which the post covers. «Головна вождиня» is a plausible rendering of Grand Chief. «Лора Бенедікт» is fine. «Головна вождиня» may not be the standard form (the usual form is «великий вождь»/«верховна вождиня»), so this is a minor wording issue. The «Mohawk Council of Akwesasne» name is introduced in parentheses in the glossary style, but the Mohawk glossary term is used correctly. Accuracy is otherwise faithful, with the one minor slip being the place-name transliteration.

Language: mostly natural. «Поліцейська служба могавків Аквесасне» is fine. «офіцери» in the quote is a calque of "officers", where «поліцейські» would be more natural. «Рада могавків Аквесасне» is fine.

Headline: it is a neutral summary of the procedure (money and a new station). It has no tension, stakes or human reaction. It leaves out the OPP and the joint patrols. It does not describe what the Mohawk police are. At 9 words it is within the limit, but it is flat. The Benedict quote about Mohawk officers being first responders and knowing the community would give a stronger angle.

Story: the lede is the deal itself (a procedural, retelling-style opening). The order is not ideal: the patrol detail is split from the OPP summer focus at the end. There is no "what's next" beyond the summer patrols. The post does not say why it matters to Ukrainian readers in Canada, which is fine since it doesn't force it. Overall it is a correct retelling but not a strong newsroom piece. The ending on the OPP patrol focus is acceptable as forward-looking.

### quebec-museum

**Виставка харків'янки Лисенко відкриває оновлений музей у Монреалі**

«Я хотіла, щоб люди побачили Харків як місто світла, студентів і музики, а не лише як місце з новин», — сказала художниця Катерина Лисенко (Kateryna Lysenko) на попередньому показі в четвер. Уродженка Харкова, яка з 1998 року живе в Монреалі, представила виставку-огляд своєї творчості. Цією виставкою в суботу відкривається оновлений Музей сучасного мистецтва Монреаля (Musée d'art contemporain de Montréal).

Експозиція налічує 60 робіт. Серед них — серія великих полотен, які Лисенко написала після поїздки до рідного міста 2023 року. Виставку можна оглянути до 12 квітня.

Музей зачинявся на чотирирічну реновацію вартістю 40 млн доларів. Будівля на Place des Arts отримала 2000 квадратних метрів додаткових виставкових площ, новий вхід з боку вулиці Сент-Катрін (Sainte-Catherine) і безкоштовну публічну терасу.

Вхід до музею безкоштовний у першу неділю кожного місяця."

Judge: Accuracy: facts match the source (60 works, 2023 trip, 1998, 12 April, 2,000 m², $40M, four years). Minor issues: "Музей зачинявся" is a slight inference (the source says only that the renovation lasted four years); the "Place des Arts" venue is left in Latin script without explanation; a stray closing quotation mark after the last sentence. Language: mostly natural. "Виставка-огляд" and "оглянути" are acceptable. "Експозиція налічує" is slightly bureaucratic. Calling the museum "Музей сучасного мистецтва Монреаля" is a calque-like rendering of the official name, but it is acceptable. Headline: it is flat and reads like a neutral summary. It doesn't carry the human angle, which is Lysenko wanting Kharkiv seen as a city of light and music. "Відкриває" is slightly ambiguous, and the museum is not named. It is within 12 words. Story: the lede with the quote is strong and puts a Ukrainian person at the centre. The order is clear. It ends with a free-entry fact rather than a stronger forward-looking close. The free-admission detail is useful. The post doesn't state the reopening date, only "в суботу".

### cra-ccb-tips

**Без декларації навіть родини без доходу можуть втратити допомогу на дітей**

Агенція доходів Канади (CRA) нагадує: щоб без перерви отримувати канадську допомогу на дітей (CCB), родини мають подати податкову декларацію до 30 квітня. Це стосується й тих, хто торік не мав доходу.

Розмір допомоги щороку в липні перераховують за чистим доходом родини за попередній рік. Якщо в CRA немає декларації від обох батьків, виплати в липні припиняються. Їх поновлюють, коли декларацію подадуть і опрацюють. Максимальна допомога на дитину віком до шести років нині становить 8 157 доларів на рік.

Що можна зробити:
• Переконайтеся, що обоє батьків подали декларацію до 30 квітня, навіть якщо хтось торік не мав доходу.
• Якщо ще не оформили допомогу, подайте заявку в особистому кабінеті CRA My Account, щойно отримаєте номер соціального страхування (SIN).
• Можна надіслати заявку поштою: заповніть форми RC66 та RC66SCH. У другій запитують про статус резидентства й доходи поза межами Канади.
• Якщо дохід невисокий, подайте декларацію безкоштовно через громадські волонтерські податкові клініки.

Judge: Facts, numbers, forms and the deadline match the source. Glossary names are used correctly on first mention.
- Headline says families "can lose" the benefit, but the source says payments stop in July and resume once the return is filed and processed. This is a slight overstatement.
- The headline leaves out the April 30 deadline, which is the most concrete hook.
- The lede is a plain restatement of the CRA reminder. It does not open with what changes or who is affected.
- The first bullet repeats the lede almost word for word.
- The post does not say that the form-based and My Account routes are for newcomers, which is the part most relevant to this audience.
- The post ends on a list of actions. It has no forward-looking line, such as what happens in July.
- The list stays within the source and adds no invented specifics.

### health-canada-recall-tips

**Три партії дитячої суміші Maple Meadow у Канаді можуть містити небезпечну бактерію**

Міністерство охорони здоров'я Канади (Health Canada) закликає батьків припинити користуватися трьома партіями сухої дитячої суміші Maple Meadow. Вони можуть бути заражені бактерією Cronobacter. Про випадки захворювання не повідомляли.

Йдеться про банки по 800 грамів, які продавали в продуктових крамницях і аптеках по всій Канаді. Термін придатності в них спливає в червні 2027 року. Коди партій надруковані на денці кожної банки.

Інфекція, яку спричиняє Cronobacter, трапляється рідко, але для новонароджених може бути серйозною. Найбільший ризик — для дітей, які народилися передчасно або мають ослаблений імунітет. Симптоми: гарячка, відмова від їжі, незвичний плач і дуже низька активність.

Відкликану суміш не можна давати дітям. Її можна повернути до крамниці, де купили, і отримати гроші назад. Якщо після суміші в дитини з'явилися симптоми, треба негайно звернутися до лікаря або зателефонувати на номер 811.

Що можна зробити:
• Перегляньте вдома банки Maple Meadow по 800 грамів: код партії надрукований на денці, а термін придатності спливає в червні 2027 року.
• Відкладіть відкликану суміш окремо, щоб її випадково не використали, і віднесіть до крамниці, де купували.
• Стежте за станом дитини, яка пила цю суміш: за будь-яких симптомів одразу телефонуйте лікарю або на номер 811.
• Якщо не впевнені щодо коду партії, не годуйте дитину цією сумішшю й запитайте в лікаря чи фармацевта, чим її замінити.

Judge: Accuracy: the facts match the source. The "Що можна зробити" list adds a mild slip: "Термін придатності спливає в червні 2027" is not the same as "best-before dates in June 2027". Telling parents to check that date could suggest all June 2027 cans are affected, and the source says the lot codes are the identifier. The advice to ask a doctor or pharmacist what to use instead is safe and general. "Не впевнені щодо коду партії" is vague because the source gives no lot codes.
Language: mostly natural. "Термін придатності" is a slight shift from "best before" (it should be "найкраще спожити до"). "Низька активність" is a weak rendering of "very low energy". "Гроші назад" is a bit colloquial.
Headline: correct and clear, and it names the brand and the risk. It is flat and procedural, so it carries no stakes or tension, such as "stop feeding". It is also about 12 words, so it is borderline. It does not say that Health Canada issued a recall or that no illnesses have been reported.
Story: the lede is a standard recall retelling. It does not open with the action that matters most to parents, which is to stop feeding the formula. "Про випадки захворювання не повідомляли" is placed early and could reassure readers too much. The text has no quote and no "what's next". The action list repeats the body and adds padding. The glossary name for Health Canada is used correctly.

### region-quebec-story

**Суд Квебеку залишив ліміт на дитсадки, хоч у черзі 33 тисячі дітей**

Апеляційний суд Квебеку (Quebec Court of Appeal) залишив чинним обмеження на кількість нових дозволів для субсидованих дитячих садків — не більше 2000 на рік. Суд відхилив скаргу коаліції батьківських організацій.

Рішення ухвалили одностайно: усі три судді були за. Його оголосили в четвер.

Коаліція вважала ліміт несправедливим щодо новоприбулих, адже саме такі родини частіше стоять у списках очікування на місце в садку. Суд із цим не погодився. Він визнав, що провінція має право сама планувати розвиток мережі.

За даними міністерства сім'ї Квебеку, у списку очікування близько 33 тисяч дітей.

Коаліція ще може оскаржити рішення. Її адвокат Марк-Андре Трембле (Marc-André Tremblay) повідомив, що клієнти розглядають звернення до Верховного суду Канади. На це в них є 60 днів.

Failed checks: facts: missing: 3[-–—:]0|одноголосно|трьох суддів|троє суддів|усі троє

Judge: Accuracy: facts match; minor issues: "Families Ministry" rendered as "міністерство сім'ї Квебеку" (fine), but the headline implies a causal link ("хоч") that the source doesn't state, and the "newcomer families" claim is the coalition's argument, which the post attributes correctly. "Одностайно: усі три судді були за" is redundant and the "були за" phrasing is slightly colloquial. "Відхилив скаргу" is acceptable, but "апеляцію/позов" would be more precise; "суд із цим не погодився" is a slight inference (court said province can plan growth). "клієнти розглядають звернення" is a bit bureaucratic. Headline: 12 words limit OK (10 words), but it is a fairly neutral procedural summary; "Суд Квебеку" is vague (Court of Appeal), doesn't mention newcomers/parents or the stakes for families. Story/usefulness: no concrete lede with people or what changes for readers; no explanation of why it matters to newcomer Ukrainians (honest connection: newcomers more likely on waiting lists is only the coalition's claim). The ending is on what's next (good), but the order is a flat retelling; the lawyer's quote isn't used (none in source). Duplicate "Quebec Court of Appeal" English in parentheses is unnecessary. Does not say that the 2,000 cap applies to new subsidized permits per year in a way that clarifies what it means for waiting lists.

### whole-story

**У Вінніпегу закривають вечірні курси англійської — найбільше втратять працюючі новоприбулі**

Агенція Prairie Welcome Centre, що допомагає новоприбулим облаштуватися, завершує вечірні курси англійської 31 березня. Найбільше від цього втратять ті, хто працює вдень, каже її керівниця.

Цього року грант агенції зменшився на 18% через зміну в розподілі федеральних коштів на підтримку новоприбулих. Денні курси та семінари з пошуку роботи тривають.

Виконавча директорка Лена Гарт (Lena Hart) пояснює, що вечірні заняття відвідували здебільшого люди, зайняті протягом дня. «Це студенти, які мають дві роботи й дітей удома. Саме їх ми й втратимо», — сказала вона.

Торік агенція допомагала приблизно 2400 новоприбулим. Близько 1100 із них приїхали з України за програмою CUAET, а приблизно 300 із цих українців ходять на вечірні курси.

Ті, кого це стосується, можуть перейти на онлайн-курс, який проводить провінція. Він починається 7 квітня, а реєстрація відкривається 3 березня. Інший варіант — записатися до списку очікування на денні курси.

Judge: Facts, numbers and dates all match the source, and the CUAET glossary name is used. Problems: (1) The lede repeats the headline, and the director is first called "її керівниця" and only later named, so the same point is made twice. (2) The phrase "ті, хто працює вдень" is slightly clumsy. (3) The 300 Ukrainians who attend evening classes is the key local number, but it sits in the fourth paragraph and is not in the lede or headline. (4) The headline is clear and under 12 words, but it doesn't mention Ukrainians or the funding cut, so it is less specific for this audience. (5) The ending lists options and dates, which works as "what's next", but the quote could sit closer to the top.

### headline-key-idea

**«Не хочу ваших $2000»: фермерка не пускає на землю геодезистів залізниці**

«Я не хочу ваших 2000 доларів. Ця ферма в моїй родині вже 110 років», — каже Рут Кімбол (Ruth Kimball), яка господарює поблизу Маркдейла (Markdale). Дозволу на обстеження своєї землі вона досі не підписала.

Власники ділянок в окрузі Грей (Grey County) отримують нові листи. У них федеральна компанія Northline, створена, щоб спланувати й збудувати пасажирську залізницю між Оуен-Саундом (Owen Sound) і Торонто, просить пустити на землю геодезичні бригади. За доступ вона пропонує 2000 доларів. Польові дослідження, пояснюють у компанії, потрібні, щоб обрати маршрут.

Група мешканців Stop the Northline Route, яка виступає проти проєкту, стверджує, що деяким власникам пропонували до 8000 доларів. У Northline наголошують: власники можуть відмовитися, а без письмового дозволу обстежень не проводитимуть. З питаннями можна звертатися до земельного офісу компанії.

Що можна зробити:
• Не підписуйте дозвіл одразу: уважно прочитайте лист і з'ясуйте, що саме він дозволяє.
• Перед підписанням запишіть свої запитання до компанії Northline й попросіть письмові відповіді.
• Покажіть лист юристові, який працює із земельним правом, і порадьтеся щодо умов доступу.
• Зберігайте копії листів і всіх паперів, які підписуєте або надсилаєте.

Judge: Facts, names and numbers match the source ($2,000, up to $8,000, 110 years, Markdale, written permission, land office). The "what to do" advice is general and safe, with no invented specifics.

Headline: it is 11 words and uses the human reaction. But "не пускає на землю" slightly overstates the source, which says only that she has not signed. It also leaves Northline undescribed, and the generic "залізниці" does not say it is the federal company building the Owen Sound–Toronto line. The county is also missing.

Language: mostly natural. "Земельний офіс" is a slight calque of "land office". "Геодезичні бригади" is acceptable, but "survey crews" could be rendered more naturally. "Пустити на землю" is fine.

Story: it opens strongly with the quote. It does not say why this matters to the Ukrainian-Canadian audience, for example landowners among them. It ends on a generic tips list instead of what comes next. The lede puts the quote before the news that new letters are arriving, so the context comes a little late.

