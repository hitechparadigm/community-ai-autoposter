# Evaluation results

2026-12-06 · model `claude-sonnet-5-5` · prompts `fa349032` · 11/11 posts written · 1/1 bad sources held back · **6/12 passed every check** · 73 Claude calls · $0.83 ($0.076 per post)

| Check | Pass rate |
| --- | --- |
| facts | 91% |
| glossary | 100% |
| people | 100% |
| names_kept | 100% |
| language | 100% |
| form | 82% |
| reviewer | 100% |
| grounded | 100% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 3.91 |
| language | 4.09 |
| usefulness | 3.64 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ucc-mentorship | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ircc-cuaet-pr | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | 3/4/4 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| quebec-museum | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| cra-ccb-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | 4/4/4 |
| guard-wrong-source | ✅ guard: held back | | | | | | | | |
| region-quebec-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/5/4 |

## Details

### min-wage-mb

**У Манітобі з 1 жовтня мінімальна зарплата сягне 16,50 долара за годину**

Уряд Манітоби оголосив у вівторок, що з 1 жовтня мінімальна оплата праці в провінції становитиме 16,50 долара за годину. Підвищення — 65 центів. Його прив'язано до рівня інфляції, як вимагає закон, ухвалений 2023 року.

За словами міністра праці Деніела Моро (Daniel Moreau), мінімальну зарплату отримують близько 40 тисяч працівників, здебільшого в роздрібній торгівлі та закладах харчування. На пресконференції у Вінніпезі він пояснив, що родини й надалі відчувають зростання цін на продукти та оренду, а перегляд ставки допомагає зарплатам не відставати від цін.

Торгова палата Манітоби (Manitoba Chambers of Commerce) зауважила, що малий бізнес візьме додаткові витрати на себе. Вона просить уряд у наступні роки повідомляти роботодавців про зміни заздалегідь. Водночас багато членів палати й так платять більше за мінімум, щоб залучити персонал.

Нова ставка діятиме для всіх відпрацьованих годин з 1 жовтня, зокрема для студентів і працівників на неповну ставку. У Манітобі мінімальна зарплата залишиться нижчою, ніж у Британській Колумбії, але вищою, ніж у Саскачевані.

Judge: Accuracy: facts, numbers, names and dates match the source. Minor point: "Торгова палата Манітоби" is a loose rendering of Manitoba Chambers of Commerce (the source name is plural, "Chambers"; the usual Ukrainian is "Торгові палати Манітоби" or "Палата торгівлі"), which is a small naming slip. "Деніела Моро" is fine. Language: mostly natural. "сягне" in the headline is a bit loose for a planned increase. "візьме додаткові витрати на себе" is slightly calqued from "absorb"; "покриє" or "візьме на себе додаткові витрати" is more natural. "мінімальна оплата праці" and "мінімальна зарплата" are used interchangeably, which is acceptable. "на неповну ставку" is fine. "Водночас" is slightly off, since the source doesn't say this contrasts with the previous point. Usefulness: the post is clear and complete, but it is a plain rewrite of the source. The headline is generic and says nothing about people. The post doesn't spell out what it means for Ukrainian newcomers working in retail or food service, such as how much more they will earn per hour. It has no short practical line, and the last sentence about other provinces is vague. No padding or repetition.

### rcmp-deepfake

**У Великому Ванкувері 85 людей втратили $2,3 млн через шахраїв з дипфейк-відео**

Канадська королівська кінна поліція (RCMP) попереджає мешканців Великого Ванкувера про романтичні шахрайства, у яких зловмисники видають себе за інших людей за допомогою відео, створеного штучним інтелектом. Цього року 85 людей у регіоні повідомили про втрати загалом на 2,3 млн доларів.

Здебільшого шахраї знайомляться із жертвою в застосунку для знайомств або в соцмережах. Потім вони проводять короткі відеодзвінки, під час яких обличчя і голос підмінює дипфейк. Коли довіра з'являється, починають просити гроші: нібито на лікування, через заблокований банківський рахунок або для вигідної інвестиції. «Дзвінки виглядають справжніми, і саме тому ці схеми так добре працюють», — каже сержантка Прія Сандху (Priya Sandhu) з підрозділу фінансових злочинів RCMP у Суррі (Surrey).

Поліція називає ознаки обману: співрозмовник не може зустрітися наживо, дзвінок раптово уривається, щойно попросити його повернути голову, або від вас вимагають криптовалюту чи подарункові картки. Якщо ви вже переказали гроші, негайно зверніться до банку, а потім повідомте місцеву поліцію та Канадський антишахрайський центр (Canadian Anti-Fraud Centre).

Judge: Accuracy: "втратили" in the headline is slightly firmer than the source ("reported losing"), and it's fine, but "нібито на лікування" narrows "medical emergency" a bit. The source says "so far this year", and the post says "Цього року", which is acceptable. "Сержантка" is fine. Language: "Коли довіра з'являється" is slightly awkward (better "Коли довіра встановлена/з'являється довіра"); "підмінює дипфейк" is a bit clumsy; "вигідної інвестиції" adds "profitable", while the source says only "investment opportunity". "негайно зверніться до банку, а потім повідомте" adds the order "then", which the source doesn't state. Usefulness: the headline is concrete and clear, and the signs are useful. The post lacks a distinct "what to do" section, and the Ukrainian-community angle is missing, but it has no padding.

### ucc-mentorship

**В Едмонтоні 120 волонтерів допомагатимуть новоприбулим українцям з роботою, житлом і документами**

Альбертська провінційна рада Конгресу українців Канади (Ukrainian Canadian Congress, КУК) запустила в Едмонтоні програму менторства для українців, які приїхали до Канади за програмою CUAET. Вона поєднує новоприбулих зі 120 менторами.

Усі наставники — волонтери. Здебільшого це канадські українці, які працюють у кваліфікованих робітничих професіях, медицині та інженерії. Наставник зустрічається з підопічним щонайменше двічі на місяць протягом шести місяців. Він допомагає шукати роботу, підтверджувати кваліфікацію, орендувати житло й заповнювати державні бланки.

Програму фінансує приватний фонд Prairie Bridges Foundation із Калгарі. Він виділив 250 тисяч доларів на два роки.

Заявки від новоприбулих і від охочих стати менторами приймають до 15 січня. Координаторка програми Галина Мороз (Halyna Moroz) каже: «Багато хто приїхав із міцним фахом, але не знає, як тут усе працює, а їм ніхто цього не пояснює. Ментор заощаджує місяці спроб і помилок». Якщо вистачить коштів, наступного року програму розширять на Калгарі.

Judge: Accuracy: "work in the trades" became "кваліфікованих робітничих професіях", which is a slight reinterpretation of "trades". "Prairie Bridges Foundation ... committed $250,000 over two years" is rendered as "виділив" (allocated), which is slightly different from "committed". The headline says 120 volunteers "допомагатимуть", which is fine. The source says "120 volunteer mentors", so the claim that all mentors are volunteers is OK. Language: "бланки" is a bit dated or russianism-tinged, and "формами/анкетами/документами" would be better. "новоприбулим" is acceptable. "Заощаджує місяці" is fine. The quote's "а їм ніхто цього не пояснює" is a slight rephrase of "nobody tells them" and is acceptable. The text says "Альбертська провінційна рада", which is clumsy; "Провінційна рада КУК в Альберті" would be better. The glossary form is used as required, with the English name added in brackets. Usefulness: clear and concrete, and it has a good headline. It lacks a how-to-apply contact or next step, but the source doesn't give one. It doesn't say the Calgary expansion depends on funding in a clunky way, and it handles this well. The January 15 deadline has no year, as in the source.

### ircc-cuaet-pr

**Українці з CUAET зможуть подати на постійне резидентство, але лише 10 000 заявок**

Міністерство імміграції, біженців і громадянства Канади (IRCC) відкриє новий шлях до постійного резидентства (PR) для українців, які приїхали за програмою CUAET. Про це відомство повідомило в четвер.

Прийом заявок розпочнеться 2 березня. Міністерство прийме щонайбільше 10 000 заявок. Кандидатам потрібен щонайменше рік повної зайнятості в Канаді, набутий після приїзду за CUAET. Також треба скласти мовний тест: щонайменше 5 балів за канадським рівнем CLB з англійської або NCLC з французької. У заявку можна включити членів родини, які перебувають у Канаді. Тим, хто подається поза Квебеком, слід планувати оселитися за межами цієї провінції: вона сама відбирає іммігрантів.

Конгрес українців Канади (Ukrainian Canadian Congress) вітає рішення, але вважає ліміт замалим. З 2022 року за CUAET приїхало понад 300 000 людей. За оцінкою організації, десятки тисяч із них досі мають тимчасовий статус.

Міністерство імміграції Канади оприлюднить посібник із подання заявки та перелік потрібних документів за два тижні до відкриття прийому.

Failed checks: facts: missing: CLB 5; form: title too long

Judge: Accuracy: "5 балів за рівнем CLB" misstates CLB/NCLC 5, which is a language level, not points. The Ukrainian Canadian Congress is given with the English name in brackets instead of the glossary form (КУК). The source says the group "welcomed the announcement", but the post says "вітає рішення". The 300,000 figure is stated as plain fact, while the source's wording leaves it unclear who gave it. Language: "повної зайнятості" is a clumsy rendering of full-time work (better "повний робочий день"). "Новий шлях" and "Тим, хто подається" are slightly stiff. Usefulness: the post says what happened and gives the main conditions. The headline is clear, but "лише" adds an evaluative slant and it is not about people. It says nothing about what applicants should do now, such as the guide due two weeks before opening, and the final paragraph repeats the ministry's name.

### statcan-population

**Населення Канади зростає найповільніше з 2020-го: тимчасових резидентів поменшало на 65 тисяч**

Населення Канади в третьому кварталі зросло лише на 0,2 %. Для цього періоду це найповільніший приріст від 2020 року, повідомило Статистичне управління Канади (Statistics Canada). Станом на 1 жовтня в країні жили 41,7 млн людей.

Зростання майже повністю забезпечили нові постійні резиденти. Кількість тимчасових резидентів, зокрема міжнародних студентів та іноземних працівників, скоротилася на 65 тисяч. Це наслідок обмежень на видачу дозволів на навчання та змін у програмах тимчасової праці, які федеральний уряд запровадив за останні два роки. Оттава хоче, щоб частка тимчасових резидентів у населенні зменшилася.

Серед провінцій найшвидше зростала Альберта — на 0,5 %. В Онтаріо та Британській Колумбії приріст був нижчим за 0,1 %. Економісти кажуть, що повільніше зростання може послабити тиск на орендну плату у великих містах. Водночас воно може поглибити нестачу працівників у медицині та будівництві.

Judge: Accuracy: mostly faithful. Minor slips: "non-permanent residents" rendered as "тимчасові резиденти" (acceptable), but "most of the growth from new permanent residents" okay. Source says the caps were "announced" over two years, the post says "запровадив" (introduced) — a slight shift. "Станом на 1 жовтня в країні жили 41,7 млн" is fine. "Менше 0,1%" fine. Language: "Оттава" is the government metonym, but should be "Оттава" with clarity (source "Ottawa"); okay but the spelling normally "Оттава". "поменшало" in headline is colloquial; "найповільніше з 2020-го" loses "for that period/third quarter" nuance, so headline slightly overstates (it is the slowest Q3 since 2020, not slowest overall). "Приріст від 2020 року" is a calque-ish ("з 2020 року"). "Нестачу працівників" is fine. Usefulness: clear summary, but no explanation of what it means for Ukrainians in Canada (students, temporary workers, rents), no practical angle; the headline is abstract and not about people; the final paragraph is slightly dense. Glossary terms not required here as PR is not mentioned.

### akwesasne-policing

**Річку й траси біля Аквесасне патрулюватимуть разом: угода на 12 млн доларів**

Рада могавків Аквесасне (Mohawk Council of Akwesasne) і Провінційна поліція Онтаріо (OPP) підписали п'ятирічну угоду про поліцейську службу на 12 млн доларів. Про це рада повідомила в понеділок.

Поліцейська служба могавків Аквесасне (Akwesasne Mohawk Police Service) і OPP спільно патрулюватимуть річку та шосе поблизу громади. Вона розкинулася на кордонах Онтаріо, Квебеку та штату Нью-Йорк. Гроші підуть також на нову поліцейську станцію на острові Корнволл (Cornwall Island) і навчання восьми нових поліцейських.

Головна вождиня Лора Бенедикт (Laura Benedict) наголосила, що угода визнає: саме поліцейські могавків першими реагують на виклики в громаді. «Наші офіцери знають ці води й ці родини. Угода дає їм ресурси для роботи», — сказала вона.

В OPP уточнили, що спільні патрулі зосередяться на боротьбі з контрабандою та на безпеці на воді влітку.

Judge: Accuracy: the facts match the source. Two small shifts: "Mohawk police are the first responders" became "першими реагують на виклики", which adds a little detail. "Boating safety in the summer months" became "безпека на воді влітку", which is fine. The source's "council said Monday" is rendered correctly.
Language: mostly natural. "Вона розкинулася на кордонах" is awkward because the pronoun's referent is unclear (it could be read as the police service rather than the community). "Головна вождиня" is acceptable, but "Grand Chief" is usually "великий вождь/ґранд-вождиня", which is debatable. "Поліцейська служба могавків" is fine. "Угода дає їм ресурси для роботи" is fine. "Нові поліцейські" and "офіцери" are a mix of terms, though the latter is in the quote.
Usefulness: the headline is concrete but is about the agreement and not about people. The post never explains why this matters to Ukrainians in Canada, and it has no context for readers who don't know Akwesasne. "Траси" in the headline is colloquial. The post is short and has no padding, but the audience relevance is weak.

### quebec-museum

**Музей сучасного мистецтва Монреаля відкривається виставкою художниці з Харкова**

Музей сучасного мистецтва Монреаля (Musée d'art contemporain de Montréal) у суботу знову відчиняє двері для відвідувачів. Реконструкція будівлі тривала чотири роки й коштувала 40 млн доларів. Першою виставкою стала ретроспектива художниці з Харкова Катерини Лисенко (Kateryna Lysenko), яка живе в Монреалі з 1998 року.

На виставці — 60 робіт. Серед них серія великих полотен, які Лисенко написала після поїздки до рідного міста 2023 року. Експозиція працюватиме до 12 квітня. На попередньому показі в четвер художниця сказала: «Я хотіла, щоб люди бачили Харків як місто світла, студентів і музики, а не лише як місце з новин».

Музей на Place des Arts збільшив площу галерей на 2000 квадратних метрів. У ньому з'явилися новий вхід з боку вулиці Сент-Катрін (Sainte-Catherine) і безкоштовна тераса для всіх охочих. Першої неділі кожного місяця вхід до музею вільний.

Judge: Accuracy: facts match the source. Minor issues: "ретроспектива" is a stretch for "survey" (the source says survey, which is close to an overview); "$40-million" is rendered as "40 млн доларів" without saying they are Canadian dollars, though the source doesn't say either. Language: mostly natural. "знову відчиняє двері" is fine. "збільшив площу галерей на 2000 кв. м" is slightly clumsy because the source says "added 2,000 square metres of gallery space". "Сент-Катрін" is acceptable, though the usual Ukrainian form is "Сент-Кетрін" or "Сент-Катрін". "Вхід вільний" is fine. Usefulness: the headline is informative but not very gripping and has no quote or person-centred hook. The post never says why it matters to Ukrainians in Canada beyond the Kharkiv link. It leaves out the practical details of the free terrace and the free first Sundays, which are included, but gives no ticket prices or hours (not in the source). The structure is clear, and the order of the details could be better, with the practical information coming earlier.

### cra-ccb-tips

**Без декларації обох батьків допомога на дітей у Канаді зупиниться в липні**

Агенція доходів Канади (CRA) нагадала родинам: щоб не втратити канадську допомогу на дітей (CCB), податкову декларацію потрібно подати до 30 квітня. Це стосується й тих, хто торік не мав доходу.

Розмір допомоги щороку в липні переглядають за чистим доходом родини за попередній рік. Якщо в CRA немає декларації від обох батьків, виплати припиняються й відновлюються лише після того, як декларацію подадуть і опрацюють. Максимальна допомога на дитину до шести років нині становить 8157 доларів на рік.

Що можна зробити:
• Переконайтеся, що другий з батьків теж подав декларацію до 30 квітня, навіть із нульовим доходом, — інакше виплати CCB зупиняться.
• Якщо ще не оформили допомогу, подайте заявку в особистому кабінеті CRA My Account після отримання номера соціального страхування (SIN).
• Можна подати заявку й поштою: заповніть форму RC66 разом із RC66SCH, де питають про статус резидента та дохід за межами Канади.
• Якщо дохід невисокий, зверніться до волонтерської податкової клініки у вашій громаді — там допоможуть із декларацією безкоштовно.

Judge: Accuracy: the source says "2026 income tax return" and the post drops the year, which is a minor omission. The source says payments stop "until the return is filed and processed", and the post says payments "resume", which is a small inference. The advice to check that the other parent filed "до 30 квітня" matches the source. The "dохід за межами Канади" detail is correct. "Нагадала" and "торік" are fine. The source says the CRA "says" the maximum benefit is $8,157 "now", and the post states this without attribution, which is acceptable.
Language: mostly natural. "Розмір допомоги щороку в липні переглядають" is a slightly awkward impersonal construction. "Канадська допомога на дітей (CCB)" is used in the glossary form, but the headline uses "допомога на дітей у Канаді" and the lead uses "канадську допомогу на дітей". The glossary form is "канадська допомога на дітей" and is used correctly on first mention in the lead. "Статус резидента" is acceptable. "Особистий кабінет CRA My Account" is fine.
Usefulness: clear headline about the consequence for families. The "Що можна зробити" list partly repeats the body text. The first bullet says "переконайтеся, що другий з батьків", which is not accurate for single-parent families. The tax clinic bullet is supported by the source. The post omits that the clinics are free "for people with modest incomes", but it says this in the bullet. Overall it is useful but slightly repetitive.

### health-canada-recall-tips

**Три партії дитячої суміші Maple Meadow відкликали в Канаді через можливе забруднення бактерією Cronobacter**

Міністерство охорони здоров'я Канади (Health Canada) попередило, що три партії сухої дитячої суміші Maple Meadow можуть бути заражені бактерією Cronobacter. Відкликані банки по 800 грамів продавали в продуктових крамницях і аптеках по всій країні. Термін придатності — до червня 2027 року. Коди партій надруковані на денці кожної банки.

Про захворювання не повідомлялося. Інфекція, яку спричиняє Cronobacter, трапляється рідко, але може бути небезпечною для новонароджених, передусім для недоношених дітей і малюків зі слабкою імунною системою. Симптоми: гарячка, малюк погано їсть, незвично плаче, дуже кволий.

Міністерство радить не годувати дітей відкликаною сумішшю та повернути її до крамниці, де її купили, — гроші повернуть. Якщо після суміші в дитини з'явилися симптоми, одразу телефонуйте лікареві або на номер 811.

Що можна зробити:
• Погляньте на денце банки Maple Meadow: там надруковано код партії, а на банці — термін придатності.
• Відкладіть банку окремо від інших продуктів, щоб ніхто не приготував із неї суміш.
• Віднесіть банку до крамниці, де її купили, — там мають повернути гроші.
• Якщо після цієї суміші в малюка з'явилася гарячка, він погано їсть чи незвично плаче, зателефонуйте лікареві або на 811 і скажіть, що дитина пила відкликану суміш.

Failed checks: form: title too long

Judge: Accuracy: "Термін придатності — до червня 2027" is a slight distortion of "best-before" (найкраще вжити до), which is not the same as expiry. Also "гроші повернуть" is stated more firmly than the source's "for a refund". The action list says "Погляньте на денце... а на банці — термін придатності", which is vague and doesn't say to check that the lot code matches the recalled lots. The post never says which lot codes are recalled, and the source doesn't give them either. It also doesn't say to check the best-before date. Language: mostly natural. "Про захворювання не повідомлялося" is a bit stiff, and "заражені" is slightly off for formula (better "забруднені"). "Малюк погано їсть" is fine. "Кволий" is okay. Usefulness: clear and practical. The headline is informative but not about people. The action list repeats the body text (padding). The advice to set the can aside is reasonable and safe. The phrase "скажіть, що дитина пила відкликану суміш" is a harmless addition.

### region-quebec-story

**Апеляційний суд Квебеку підтвердив ліміт на нові дозволи для субсидованих дитсадків**

Апеляційний суд Квебеку (Quebec Court of Appeal) залишив чинним правило, за яким провінція видає не більше 2000 нових дозволів на субсидовані дитячі садки на рік. Коаліція батьківських організацій оскаржувала цей ліміт, але суд її скаргу відхилив.

Позивачі стверджували, що обмеження несправедливе щодо новоприбулих родин, які частіше стоять у списках очікування. Троє суддів одноголосно постановили, що провінція має право планувати розвиток мережі дитсадків. Рішення оголосили в четвер. За даними міністерства сім'ї Квебеку, у черзі на місце зараз близько 33 тисяч дітей.

Адвокат коаліції Марк-Андре Трембле (Marc-André Tremblay) повідомив, що його клієнти розглядають оскарження у Верховному суді Канади. На це є 60 днів.

Judge: Accuracy: facts match (2,000 cap, 3-0, Thursday, 33,000, lawyer, 60 days). Minor: "розглядають оскарження" is fine, but "Families Ministry" rendered as "міністерство сім'ї Квебеку" adds "Квебеку" (reasonable inference, minor). "Позивачі" is slightly off for an appeal (appellants = апелянти), and "скаргу відхилив" is okay. "Одноголосно" is a fair rendering of 3-0. "Зараз" added for the waiting list, not in source. Language: mostly natural; "у черзі на місце", "залишив чинним" fine; "Позивачі" is a wrong legal term in an appeal; "Коаліція батьківських організацій" ok. The 60-day deadline sentence "На це є 60 днів" is vague — it doesn't say from when. Usefulness: headline is dry and institutional, not about people. The post doesn't explain what it means for newcomer families in Canada, and it has no practical next step. It reports the facts clearly and has no padding."

### whole-story

**У Вінніпезі закриють вечірні курси англійської: близько 300 українців шукатимуть альтернативу**

Організація Prairie Welcome Centre, яка допомагає новоприбулим у Вінніпезі, припиняє вечірні курси англійської з 31 березня. Після зміни порядку розподілу федеральних коштів її грант цього року скоротили на 18 %. Денні заняття та семінари з пошуку роботи тривають.

Торік агенція допомагала близько 2400 новоприбулим. Приблизно 1100 із них приїхали з України за програмою CUAET, а близько 300 українців ходять саме на вечірні курси. Виконавча директорка Лена Гарт (Lena Hart) пояснює, що вечорами вчаться переважно ті, хто працює вдень. «Це люди, які мають по дві роботи й дітей удома. Саме їх ми втратимо», — сказала вона.

Постраждалі студенти можуть перейти на онлайн-курс, який проводить провінція. Він стартує 7 квітня, а реєстрація відкриється 3 березня. Інший варіант — записатися до списку очікування на денні групи.

Judge: Minor date slip: the source says the classes will end on March 31, but "з 31 березня" implies they stop starting that day. All other facts match: 18%, 2,400, 1,100, about 300, April 7, March 3, the quote and the glossary form. The Ukrainian is natural, and "Постраждалі студенти" is slightly stiff. The post is useful and concrete, and it gives the alternatives with their dates. The headline is accurate and about people. It does not say that registration for the daytime waiting list or the online class has to be done on your own initiative, and it has no source-supported contact details.

