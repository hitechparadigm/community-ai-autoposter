# Evaluation results

2026-12-18 · model `claude-sonnet-5-5` · prompts `8478a9df` · 12/12 posts written · 1/1 bad sources held back · **2/13 passed every check** · 132 Claude calls · $1.94 ($0.161 per post)

| Check | Pass rate |
| --- | --- |
| facts | 100% |
| glossary | 100% |
| people | 100% |
| names_kept | 100% |
| language | 100% |
| form | 83% |
| reviewer | 100% |
| grounded | 100% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 4.25 |
| language | 4.00 |
| usefulness | 3.75 |
| headline | 3.42 |
| story | 3.17 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ucc-mentorship | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ircc-cuaet-pr | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | 4/4/4 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| quebec-museum | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| cra-ccb-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| guard-wrong-source | ✅ guard: held back | | | | | | | | |
| region-quebec-story | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | 4/4/3 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| headline-key-idea | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |

## Details

### min-wage-mb

**Манітоба з 1 жовтня підвищить мінімальну зарплату до 16,50 долара через інфляцію**

Мінімальна зарплата в Манітобі зросте на 65 центів і з 1 жовтня становитиме 16,50 долара за годину. Про це у вівторок оголосив уряд провінції. Підвищення торкнеться близько 40 тисяч працівників, здебільшого з роздрібної торгівлі та громадського харчування.

Ставку прив'язано до рівня інфляції в провінції — цього вимагає закон, ухвалений 2023 року. Міністр праці Манітоби Деніел Моро (Daniel Moreau) на пресконференції у Вінніпезі сказав: «Родини досі відчувають, як дорого коштують продукти й оренда житла, а це коригування допомагає зарплатам іти в ногу з цінами».

Роботодавці мають застосовувати нову ставку до всіх відпрацьованих годин з 1 жовтня, зокрема для студентів і працівників на неповній зайнятості.

Торгові палати Манітоби (Manitoba Chambers of Commerce) зазначили, що малий бізнес візьме ці витрати на себе. Водночас організація попросила уряд у наступні роки повідомляти роботодавців про зміни заздалегідь. За її словами, багато членів палат і так платять вище за мінімум, щоб залучити працівників.

Для порівняння: ставка в Манітобі нижча, ніж у Британській Колумбії, але вища, ніж у Саскатчевані.

Judge: Facts match the source. Language: "Родини" is better rendered as "Сім'ї"; "Торгові палати Манітоби" is a loose rendering of Manitoba Chambers of Commerce (a more standard form would be "Торгово-промислова палата Манітоби"); "працівників на неповній зайнятості" and "візьме ці витрати на себе" are a bit stiff. Headline is plain and within 12 words, but it is a neutral procedural summary. "Через інфляцію" slightly simplifies the indexation required by law, and it does not carry the stakes or the reaction that made this news (workers' cost of living versus employers' call for notice). Story: strong lede with the number and date, but the quote sits in the second paragraph. It does not say what this means for a worker's pay, for example in per-hour terms. It ends on a side comparison with BC and Saskatchewan rather than on what's next. It reads as a correct retelling and not a shaped news story.

### rcmp-deepfake

**Шахраї з дипфейк-відеодзвінками виманили в мешканців Метро-Ванкувера 2,3 млн доларів**

Канадська королівська кінна поліція (RCMP) попереджає: 85 мешканців агломерації Метро-Ванкувер цього року загалом втратили 2,3 млн доларів через любовні шахрайства, у яких використовують згенеровані штучним інтелектом обличчя й голоси.

У більшості випадків шахрай знайомиться з жертвою в застосунку для знайомств або в соцмережі. Потім вони спілкуються в коротких відеодзвінках, і підроблені обличчя та голос роблять вигадану особу переконливою.

Коли довіру здобуто, починаються прохання про гроші. Приводи бувають різні: термінова медична допомога, заблокований банківський рахунок, вигідні інвестиції.

«Дзвінки виглядають справжніми, і саме тому такі шахрайства настільки ефективні», — каже сержантка відділу фінансових злочинів RCMP у місті Суррей (Surrey) Прія Сандху (Priya Sandhu).

У поліції назвали ознаки, на які варто зважати:
▪️ співрозмовник не може зустрітися наживо;
▪️ дзвінок раптово обривається, щойно його просять повернути голову;
▪️ від вас просять криптовалюту або подарункові картки.

Тим, хто вже переказав гроші шахраєві, поліція радить одразу зв'язатися з банком, а також повідомити місцеву поліцію та Канадський антишахрайський центр (Canadian Anti-Fraud Centre).

Judge: Accuracy: the headline says scammers "виманили" $2.3M "в мешканців Метро-Ванкувера". The source says 85 people reported losing a combined $2.3M, so the headline slightly overstates by treating all of it as proven. The body is accurate. "Цього року" is fine ("so far this year" is slightly lost). "Загалом втратили" is OK, but "reported" is dropped in the lede, so it reads as established fact.
Language: mostly natural. "Вигадану особу" and "підроблені обличчя та голос" are fine. "Зважати" is slightly off. "Любовні шахрайства" is a mild calque; "романтичні шахрайства" or "шахрайства під виглядом романтичних стосунків" would be more natural. "Каже сержантка ... Прія Сандху" is fine.
Headline: the verb and subject are fine, and it has 10 words. But it is a flat summary with no tension or human angle, which the editor's notes ask for. It also does not say that these are romance scams or that police are warning people. "Шахраї з дипфейк-відеодзвінками" is clumsy.
Story: the lede is a correct retelling, with the RCMP warning first, then the number. It does not open with a stronger human or stakes angle. The quote is placed well. The ending is a list of advice, with no "what next" beyond that. The glossary name RCMP is used correctly. No "Що можна зробити" section, but the advice is included from the source. Overall it is a correct but standard retelling.

### ucc-mentorship

**В Едмонтоні 120 волонтерів стануть наставниками для українців, прибулих за програмою CUAET**

Провінційна рада Альберти Конгресу українців Канади (Ukrainian Canadian Congress, КУК) запустила в Едмонтоні програму наставництва для українців, які приїхали до Канади за програмою CUAET. Новоприбулих поєднують зі 120 волонтерами-наставниками.

Більшість наставників — канадські українці, які працюють у кваліфікованих робітничих професіях, медицині та інженерії. З підопічним вони зустрічатимуться щонайменше двічі на місяць упродовж шести місяців.

Наставники допомагають шукати роботу, визнавати кваліфікацію, орендувати житло та заповнювати документи для державних установ.

Координаторка програми Галина Мороз (Halyna Moroz) пояснює, навіщо це потрібно:

«Багато людей приїхали з сильними навичками, але не знають, як тут усе працює, і їм ніхто цього не пояснює. Наставник заощаджує місяці спроб і помилок».

Програму фінансує приватний фонд Prairie Bridges Foundation з Калгарі. Він виділив на два роки 250 тисяч доларів.

Заявки приймають до 15 січня — і від новоприбулих, які хочуть мати наставника, і від добровольців. Наступного року рада планує поширити програму на Калгарі, якщо вистачить коштів.

Judge: Glossary: the Congress name is not in the exact required form. The post gives «Конгресу українців Канади (Ukrainian Canadian Congress, КУК)», with the English name added, instead of «Конгрес українців Канади (КУК)». The Latin «Halyna Moroz» in brackets after the Ukrainian name is clutter. "Кваліфікованих робітничих професіях" adds "кваліфікованих", which is not in the source (the source says "trades"), a small stretch. «Поєднують» for "pairs" is slightly calqued, and «прибулих» is stiff. The headline is a neutral summary of the programme. It doesn't carry the stakes the editors asked for: newcomers have skills but don't know how things work. It also doesn't say who runs the programme, and CUAET isn't explained. It is 12 words, so it fits the limit. The lede is procedural (launch, numbers) and doesn't open with the problem or a strong detail. The quote is placed well, and the ending on the deadline and the Calgary expansion works. The funding line doesn't say what currency the amount is in, but the source doesn't either.

### ircc-cuaet-pr

**Канада відкриє українцям з CUAET шлях до PR, але прийме лише 10 тисяч заяв**

Українці, які приїхали до Канади за програмою CUAET, зможуть подати заяву на постійне резидентство (PR). Про це в четвер повідомило міністерство імміграції, біженців і громадянства Канади (IRCC). Заяви почнуть приймати від 2 березня, а ліміт становить 10 тисяч.

Умови такі:
▪️ щонайменше рік роботи на повну ставку в Канаді після приїзду за CUAET;
▪️ результат мовного тесту не нижчий за CLB 5 з англійської або NCLC 5 з французької.

Членів родини, які перебувають у Канаді, можна вказати в тій самій заяві. Заявники, які перебувають поза Квебеком, мають також планувати жити поза ним: ця провінція самостійно відбирає іммігрантів.

Конгрес українців Канади (КУК) привітав рішення, але вважає ліміт замалим. За даними організації, з 2022 року за програмою CUAET до Канади приїхали понад 300 тисяч українців, а десятки тисяч із них досі мають тимчасовий статус.

Міністерство імміграції Канади пообіцяло оприлюднити посібник із подання заяв і перелік потрібних документів за два тижні до відкриття прийому.

Failed checks: form: title too long

Judge: Accuracy: facts, numbers and dates match the source. Minor issues: "ліміт становить 10 тисяч" is fine, but "зможуть подати заяву" slightly overstates, because only those who meet the conditions can apply. The headline says "прийме лише 10 тисяч заяв", while the source says "up to 10,000" (a cap) – acceptable but "лише" is a judging word. Language: natural overall. "Ліміт замалий" is acceptable; "вказати в заяві" is fine. "Ця провінція самостійно відбирає іммігрантів" is fine. The lede repeats the cap twice (headline and first paragraph) and the conditions list is introduced with "Умови такі". Headline: has a verb and a clear subject, but "CUAET" and "PR" are not described in the headline, and "лише" is judging. It does carry the tension (the cap), which fits the editor's note, but it is 13 words or so (Канада відкриє українцям з CUAET шлях до PR, але прийме лише 10 тисяч заяв = 13 words), so it slightly exceeds the 12-word limit. Story: a correct retelling in source order. The lede is procedural, with no human angle. The KUK reaction is paraphrased with no direct quote. The ending (guide to be published two weeks before opening) is a good "what's next" close. It does not state a concrete date for the guide (about 16 February), which is correct because the source gives none. Glossary: all names are used correctly on first mention, although the first mention of PR comes after the headline, which is fine.

### statcan-population

**Приріст населення Канади сповільнився до 0,2 % через скорочення тимчасових резидентів**

Населення Канади у третьому кварталі зросло лише на 0,2 %. Для цього періоду це найповільніший приріст від 2020 року.

Про це в середу повідомило Статистичне управління Канади (Statistics Canada). За його оцінкою, станом на 1 жовтня в країні жили 41,7 млн людей.

Зростання майже повністю забезпечили люди, які отримали постійне резидентство (PR). Натомість кількість непостійних резидентів, зокрема іноземних студентів і тимчасових працівників, скоротилася на 65 тисяч.

Причина — обмеження федерального уряду на кількість дозволів на навчання та зміни в програмах тимчасової праці. Їх оголошували протягом останніх двох років. В Оттаві кажуть, що хочуть зменшити частку тимчасових резидентів у населенні.

Економісти зауважують: повільніше зростання населення має послабити тиск на орендну плату у великих містах. Проте воно може загострити нестачу працівників у сфері охорони здоров'я та в будівництві.

Найшвидше серед провінцій зросло населення Альберти — на 0,5 %. В Онтаріо та Британській Колумбії приріст не сягнув і 0,1 %.

Judge: Accuracy: facts and numbers match. Minor issues: "Причина" states the cause flatly, while the source only says the decline "follows" the caps (a mild causal overreach). "Люди, які отримали постійне резидентство" is a slight reinterpretation of "new permanent residents". "Найповільніший від 2020 року" is a slightly loose rendering of "since 2020". Language: mostly natural. "від 2020 року" is a calque, and "з 2020 року" would be better. "Зауважують: ... має послабити" is okay. "(PR)" is added per the glossary but sits awkwardly in the sentence. Headline: correct and plain, but it is a neutral summary, so it doesn't bring out the tension or stakes the editorial notes ask for (rents easing versus labour shortages). It is 11 words, which is fine. "Скорочення тимчасових резидентів" is a bit clumsy. Usefulness and story: a faithful retelling in source order. There is no "why it matters" for Ukrainians in Canada, such as the effect on students, workers or renters. The lede is a statistic with no human angle. It ends on provincial numbers, not on what's next, and it has no "what to do" section. The "Про це в середу повідомило..." sentence delays the attribution. It is a correct but flat retelling.

### akwesasne-policing

**Поліція могавків — перша на виклики: Аквесасне і OPP підписали п'ятирічну угоду**

Рада могавків Аквесасне (Mohawk Council of Akwesasne) і Провінційна поліція Онтаріо (OPP) підписали п'ятирічну поліцейську угоду на 12 млн доларів. Про це рада повідомила в понеділок. Велика вождиня Лора Бенедікт (Laura Benedict) заявила, що документ визнає: у громаді першими на виклики приїжджають поліцейські могавків.

Згідно з угодою Поліцейська служба могавків Аквесасне (Akwesasne Mohawk Police Service) і OPP спільно патрулюватимуть річку та шосе поблизу громади, що лежить на стику кордонів Онтаріо, Квебеку та штату Нью-Йорк. Кошти підуть також на нову поліцейську дільницю на острові Корнволл (Cornwall Island) і на навчання восьми нових поліцейських.

«Наші поліцейські знають ці води та ці родини. Угода дає їм ресурси, щоб робити свою справу», — сказала Бенедікт.

У OPP повідомили, що спільні патрулі зосередяться на боротьбі з контрабандою, а влітку — і на безпеці на воді.

Judge: Accuracy: mostly faithful. Minor slip: "Велика вождиня" is an acceptable rendering of Grand Chief, but "Рада могавків Аквесасне" and "Поліцейська служба могавків Аквесасне" are fine; "the community straddles borders" is rendered as "на стику кордонів", fine. The lede paraphrases the Benedict claim without the quote, then repeats it in the quote ("перші на виклики" and "наші поліцейські знають…"), so there is some repetition. "Island Cornwall" is rendered "острів Корнволл", which is acceptable. "Зосередяться на боротьбі з контрабандою" is a slight reframing of "focus on smuggling", but it is OK. Language: natural overall. "Поліція могавків — перша на виклики" is clipped, and "на стику кордонів" is slightly awkward. "Спільно патрулюватимуть" is fine. Headline: it is 11 words and has a verb and a subject, but it opens with a slogan-like phrase and a dash, so it carries two ideas. It does not state the amount, and it does not describe OPP (the abbreviation is not expanded in the headline). The editorial note asks for the key idea or stakes, and the headline only partly does that. It is not neutral procedure, though, so it is acceptable. Story: it is a correct retelling but not strong. The lede is the signing, with no concrete change (new station, eight officers, joint patrols) up front. There is no why-it-matters for Ukrainians in Canada, which is fine because it is not forced. The ending is OPP's focus, not what comes next. No start date or next steps are in the source, so none are given. The glossary form is used correctly, with OPP in parentheses. Mohawk is rendered as "могавки" correctly.

### quebec-museum

**Монреальський музей сучасного мистецтва після ремонту за $40 млн відкриє виставку харків’янки**

У суботу для відвідувачів знову відчиняє двері Музей сучасного мистецтва Монреаля (Musée d'art contemporain de Montréal). Першою після реконструкції тут покажуть виставку художниці з Харкова.

Будівлю на Place des Arts оновлювали чотири роки. Ремонт коштував 40 млн доларів.

Виставка присвячена творчості Катерини Лисенко (Kateryna Lysenko). Вона народилася в Харкові, а з 1998 року живе в Монреалі. В експозиції — 60 робіт. Серед них серія великих полотен, які художниця написала після поїздки до рідного міста 2023 року.

На попередньому показі в четвер Лисенко сказала:

«Я хотіла, щоб люди побачили Харків як місто світла, студентів і музики, а не лише як місце з новин».

Після реконструкції в музеї з'явилося 2000 квадратних метрів виставкових площ. Є новий вхід з боку вулиці Сент-Катрін (Sainte-Catherine) і безкоштовна публічна тераса.

Вхід до музею безкоштовний щопершої неділі місяця. Виставку Лисенко можна побачити до 12 квітня.

Judge: Facts match the source. Headline: "харків'янки" is loose, since Lysenko has lived in Montreal since 1998 (born in Kharkiv). It is a plain summary and doesn't carry the human angle the editors want (her Kharkiv series and quote). It is also ambiguous about whether the news is the reopening or the exhibition. Story: the lede is generic (reopening and cost). The Kharkiv angle is not developed beyond one line, and the quote sits mid-text. Building details follow the quote and the ending is a list of practical facts, with no sense of what comes next. Language: clean, but "2000" lacks a thousands separator ("2 000") and the apostrophe style is mixed. Minor wording like "відчиняє двері" is acceptable.

### cra-ccb-tips

**CRA: без декларації до 30 квітня допомогу на дітей призупинять з липня**

Агенція доходів Канади (CRA) нагадує родинам: податкову декларацію треба подати до 30 квітня, навіть якщо торік доходу не було. Тоді виплати канадської допомоги на дітей (CCB) надходитимуть без перерв.

Розмір допомоги щороку в липні перераховують за чистим доходом родини за попередній рік. Якщо CRA не має декларації від обох батьків, виплати зупиняються, доки її не подадуть і не опрацюють. За даними агенції, максимальна допомога на дитину віком до шести років наразі становить 8157 доларів на рік.

Подати декларацію безкоштовно можна через громадські волонтерські податкові клініки. Вони допомагають людям з невисоким доходом.

Новоприбулі, які ще не оформили CCB, можуть подати заявку через сервіс CRA My Account після отримання номера соціального страхування (SIN). Є й інший спосіб — надіслати поштою форми RC66 та RC66SCH. У другій запитують про статус проживання в Канаді та про доходи за її межами.

Що можна зробити:
• Домовтеся в родині, хто і коли подасть декларацію, щоб CRA отримала її від обох батьків до 30 квітня, навіть із нульовим доходом.
• Перш ніж подавати заявку на канадську допомогу на дітей (CCB), дочекайтеся номера соціального страхування (SIN) — він потрібен для входу в CRA My Account.
• Якщо надсилаєте форми RC66 і RC66SCH поштою, заздалегідь зберіть дані про статус проживання в Канаді та про доходи за кордоном.
• Якщо дохід невисокий, знайдіть поблизу громадську волонтерську податкову клініку й подайте декларацію безкоштовно.

Judge: Accuracy: the tip says the SIN is "needed to log in to CRA My Account". The source doesn't say that. It only says newcomers can apply through My Account after they get a SIN. This is an invented specific. The tip "agree who will file the return" is also loosely worded. The source says the CRA needs a return from each parent, so each parent files their own. The rest of the facts match: April 30, July recalculation, $8,157, forms RC66 and RC66SCH, volunteer clinics.
Headline: the abbreviation "CRA" is not explained in the headline. The "CRA: ..." colon format is slightly telegraphic. It does state the stakes (payments suspended from July) and is within 12 words.
Story: the lede is a generic reminder and doesn't open with the most concrete consequence. The newcomer and form details come after the main point but are loosely ordered. The post ends with an advice list instead of what happens next, for example the July recalculation. There is no quote, and the source has none.
Language: natural overall, and the glossary names are used correctly on first mention. The phrase "у другій запитують" is slightly clumsy.

### health-canada-recall-tips

**У Канаді відкликали дитячу суміш Maple Meadow через можливу бактерію Cronobacter**

Міністерство охорони здоров'я Канади (Health Canada) закликає батьків припинити користуватися трьома партіями сухої дитячої суміші Maple Meadow. Вона може бути забруднена бактерією Cronobacter. Про випадки захворювання поки не повідомляли.

Йдеться про банки по 800 грамів, термін придатності яких спливає в червні 2027 року. Їх продавали в продуктових крамницях та аптеках по всій країні. Коди партій надруковані на денці кожної банки.

Інфекції, спричинені Cronobacter, трапляються рідко, але для новонароджених можуть бути серйозними. Найбільше ризикують діти, які народилися передчасно або мають ослаблений імунітет. Серед симптомів — гарячка, відмова від їжі, незвичний плач і дуже низька активність.

Годувати малюків цією сумішшю не можна. Банку варто повернути в крамницю, де її купили, і отримати гроші назад. Якщо після суміші в дитини з'явилися симптоми, одразу зверніться до лікаря або зателефонуйте на номер 811.

Що можна зробити:
• Перевірте банку Maple Meadow вдома: звірте код партії на денці та термін придатності (червень 2027 року) з повідомленням про відкликання.
• Відкладіть банку з відкликаної партії окремо, щоб ніхто не приготував із неї суміш, і віднесіть її до крамниці, де купили.
• Якщо в дитини після цієї суміші з'явилися симптоми, не чекайте: телефонуйте лікареві або на 811 і скажіть, що малюк пив суміш Maple Meadow.
• Перешліть повідомлення знайомим, які годують немовля сухою сумішшю.

Judge: Accuracy: the "Що можна зробити" list adds unsourced details. "Відкладіть окремо" is fine as general advice. "скажіть, що малюк пив суміш Maple Meadow" is a harmless addition. The source says the lot codes are on the bottom of the can, but it doesn't say the codes can be checked against the recall notice, and the notice isn't linked or named. The lot codes themselves are not given in the post, so readers can't tell which lots are recalled. The source says "best-before"; "термін придатності спливає" is slightly different but acceptable. "по всій країні" is fine.
Language: mostly natural. "крамниці" is acceptable, "активність" is a bit stiff, and "денце" is OK. The first sentence ("припинити користуватися") is slightly calqued. The glossary form for Health Canada is used correctly.
Headline: it is a plain, neutral procedural summary and doesn't carry the stakes the editor's note asks for, such as babies or newborns. "дитячу суміш" is fine. It does not mention that three lots are affected or that no illnesses have been reported. It is under 12 words and has a clear subject and verb, but it reads as a plain recall notice.
Story: a correct retelling that follows the source order. The lede is the agency's action rather than a human or stakes-focused angle. There is no quote. It ends with a "forward to friends" tip, not with what happens next. The advice list repeats the body text (return the can, call 811, symptoms), which is padding.

### region-quebec-story

**Апеляційний суд Квебеку залишив ліміт на нові дозволи для дитсадків попри 33 тисячі дітей у черзі**

Апеляційний суд Квебеку (Quebec Court of Appeal) залишив чинним правило провінції: щороку видають не більше 2000 нових дозволів на субсидовані дитячі садки. Троє суддів ухвалили рішення одностайно в четвер. За даними Міністерства у справах сімей Квебеку, у списку очікування перебувають близько 33 тисяч дітей.

Правило оскаржила коаліція батьківських організацій. Вона стверджувала, що ліміт несправедливий щодо новоприбулих сімей, бо саме вони частіше опиняються в списках очікування.

Суд із цим не погодився. На його думку, провінція має право планувати розбудову мережі дитсадків.

Адвокат коаліції Марк-Андре Трембле (Marc-André Tremblay) повідомив, що його клієнти розглядають можливість оскаржити рішення у Верховному суді Канади. На це в них є 60 днів.

Failed checks: form: title too long

Judge: Accuracy: the headline's "попри 33 тисячі дітей у черзі" adds a causal and judgmental link ("despite") that the source does not make. "Розбудова мережі" is acceptable. The body is otherwise faithful: 2,000 permits, 3-0, Thursday, 33,000 children, 60 days. The source says "Families Ministry", not "Міністерство у справах сімей Квебеку"; this is a minor expansion. The 60-day deadline is not tied to the ruling date in the source, so "на це в них є 60 днів" is fine.
Language: mostly natural. "Дитсадки" is colloquial, and "дитячі садки" is used in the body. "Залишив чинним правило" is fine, but "розбудова мережі" is slightly clumsy.
Headline: 14 words, over the 12-word limit. It is also long and carries the "попри" framing, which is a judgmental twist. The editorial note asks for the key tension, such as parents' groups losing and newcomer families affected, but the headline does not say who challenged the rule. It also leaves "Quebec Court of Appeal" in English parentheses in the body only, which is fine.
Story: the lede is a correct procedural retelling. It does not say why this matters to Ukrainian newcomers, even though the newcomer-family angle is the key hook and is buried in paragraph 2. There is no quote. The ending is the next step (a possible Supreme Court appeal), which is good. Overall it is a plain retelling and not a strong newsroom piece. The glossary name "Верховний суд Канади" is used correctly.

### whole-story

**Скорочення гранту закриває вечірні курси англійської для 300 українців у Вінніпезі**

Агенція підтримки новоприбулих Prairie Welcome Centre у Вінніпезі закриває вечірні курси англійської 31 березня. Її грант цього року скоротили на 18% через зміну в розподілі федерального фінансування для поселенських послуг. Денні курси та семінари з пошуку роботи тривають.

Вечірні заняття відвідували здебільшого ті, хто вдень працює, розповіла виконавча директорка агенції Лена Гарт (Lena Hart). Торік агенція допомогла близько 2400 новоприбулим. Приблизно 1100 із них приїхали з України за програмою CUAET, і близько 300 українців ходять саме на вечірні курси.

«Це студенти, які мають дві роботи і дітей удома. Саме їх ми й втратимо», — сказала Гарт.

Ті, кого стосується закриття, можуть перейти на онлайн-курс, який проводить провінція, або попросити місце в черзі на денні заняття. Реєстрація на онлайн-курс відкриється 3 березня, а сам курс стартує 7 квітня.

Judge: Facts, numbers and dates match the source; CUAET is named per the glossary. Headline is a neutral procedural summary and does not carry the human stake the editor wants (working students with two jobs and children losing access), and it is a little clumsy ("Скорочення гранту закриває"). The lede is the closure itself rather than a person or the stakes; the strongest quote sits third and the "why it matters" is only implied. Language is mostly natural; "новоприбулим" and "місце в черзі" are acceptable but slightly bureaucratic. The ending gives next steps (registration 3 March, course 7 April), which is good, but the post does not say what the audience can do beyond that, and the source has nothing more.

### headline-key-idea

**Федеральна компанія Northline пропонує 2000 доларів за доступ до землі, фермерка відмовляється**

Власники землі в Грей-Каунті (Grey County) отримують нові листи від федеральної компанії Northline. Вона просить дозволити її бригадам провести польові дослідження на ділянках і пропонує за доступ 2000 доларів. За словами компанії, без цих досліджень не можна обрати маршрут пасажирської залізниці між Оуен-Саундом (Owen Sound) і Торонто. Northline створили, щоб спланувати й збудувати цю лінію.

Об'єднання мешканців Stop the Northline Route, яке виступає проти проєкту, стверджує, що деяким власникам пропонували до 8000 доларів. Фермерка з околиць Маркдейла (Markdale) Рут Кімбол (Ruth Kimball) листа не підписала. «Мені не потрібні ваші 2000 доларів. Ця ферма в моїй родині вже 110 років», — каже вона.

У Northline наголошують: власники можуть відмовитися, а без письмового дозволу обстежень не проводитимуть. З питаннями можна звертатися до земельного офісу компанії.

Що можна зробити:
• Не поспішайте з підписом: уважно прочитайте лист і зателефонуйте до земельного офісу компанії Northline, якщо щось незрозуміло.
• Запитайте в офісі, що саме передбачають польові дослідження і яку суму пропонують саме вам, та попросіть відповіді письмово.
• Якщо англійська дається важко, попросіть знайомого або перекладача допомогти з листом, перш ніж щось підписувати.
• Перед підписанням можна порадитися з юристом, який працює із земельними питаннями.

Judge: Accuracy: the facts match the source. Small issue: "без цих досліджень не можна обрати маршрут" is a bit stronger than "the studies are needed to choose a route". Another small issue: the advice list suggests asking for the sum "offered to you" and getting answers in writing, and the source doesn't say the offers differ. The general advice is safe, but the lawyer and translator tips are padding. Language: mostly natural. "земельного офісу" is a calque of "land office" (better "офісу з питань землі"). "наголошують" overstates what Northline said. Headline: 11 words, has a verb and no private name, and it carries the human reaction. But "Northline" is not described (the source says it is the federal company for the Owen Sound–Toronto passenger rail line), so it is unfamiliar to readers. It doesn't say what the rail project is. "Фермерка відмовляється" is vague about who she is and where she is. The offer is stated flatly with no framing of the dispute. Story: the lede is a procedural statement and the strongest element, the farmer's quote, comes in the second paragraph. There is no forward-looking close. The "Що можна зробити" list is generic and partly repeats the source.

