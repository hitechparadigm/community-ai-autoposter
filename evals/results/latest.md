# Evaluation results

2026-12-06 · model `claude-sonnet-5-5` · prompts `a10b47df` · 12/12 posts written · 1/1 bad sources held back · **4/13 passed every check** · 126 Claude calls · $1.77 ($0.148 per post)

| Check | Pass rate |
| --- | --- |
| facts | 92% |
| glossary | 100% |
| people | 100% |
| names_kept | 92% |
| language | 100% |
| form | 92% |
| reviewer | 92% |
| grounded | 100% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 4.08 |
| language | 4.00 |
| usefulness | 3.67 |
| headline | 3.67 |
| story | 3.50 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ucc-mentorship | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| ircc-cuaet-pr | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | 4/4/4 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| quebec-museum | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | 5/4/4 |
| cra-ccb-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 3/4/4 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| guard-wrong-source | ✅ guard: held back | | | | | | | | |
| region-quebec-story | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| headline-key-idea | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |

## Details

### min-wage-mb

**Манітоба підвищує мінімальну зарплату до 16,50 долара, бізнес просить більше часу**

Мінімальна оплата праці в Манітобі зросте на 65 центів і становитиме 16,50 долара за годину. Уряд провінції оголосив про це у вівторок. Нова ставка почне діяти з 1 жовтня.

Підвищення прив'язане до рівня інфляції в провінції. Така вимога міститься в законі, ухваленому 2023 року.

За словами міністра праці Манітоби Деніела Моро (Daniel Moreau), мінімальну зарплату отримують близько 40 000 працівників, переважно в роздрібній торгівлі та сфері харчових послуг. «Родини й досі відчувають, як дорожчають продукти й оренда житла. Це коригування допомагає зарплатам не відставати від цін», — сказав він на пресконференції у Вінніпезі.

Торгово-промислова палата Манітоби (Manitoba Chambers of Commerce) повідомила, що малий бізнес упорається з цією зміною, але попросила уряд у майбутньому попереджати про такі рішення заздалегідь. Багато її членів і зараз платять більше за мінімальну ставку, щоб залучити працівників.

Роботодавці мають оплачувати за новою ставкою всі відпрацьовані години, зокрема студентам і тим, хто працює неповний день. Ставка в Манітобі залишиться нижчою, ніж у Британській Колумбії, але вищою, ніж у Саскачевані.

Judge: Accuracy: mostly faithful, but "бізнес просить більше часу" and "попереджати заздалегідь" are fair; "малий бізнес упорається" slightly softens "would absorb the change"; "Моро (Daniel Moreau)" fine. Minor slip: "платять більше за мінімальну ставку" is wrong grammar/wording (should be "вище за мінімальну"), also a language issue. Language: "оплата праці... зросте", "Торгово-промислова палата Манітоби" is a free rendering of Chambers of Commerce (acceptable but not an official name); "коригування допомагає" is bureaucratic/calque; "платять більше за мінімальну ставку" is awkward. Headline: 11 words, true, but it is a fairly neutral summary with the business reaction tacked on; doesn't carry human stakes (40,000 workers, prices). Usefulness/story: lede is the procedural announcement, not a person or a strong angle; no "what's next" ending — it ends on a comparison with BC/Saskatchewan, which is weak and not explained for readers; no explicit relevance for Ukrainian newcomers working in retail/food service; ordering is fine and the minister's quote is used. Mention that the increase is 65 cents is correct. The post is a correct retelling rather than a ready-to-run story.

### rcmp-deepfake

**Діпфейк замість коханого: 85 жителів Метро-Ванкувера втратили 2,3 млн доларів**

Вісімдесят п'ятеро жителів Метро-Ванкувера цьогоріч повідомили, що втратили разом 2,3 млн доларів через романтичних шахраїв. Ті використовують відео, створене штучним інтелектом, щоб видавати себе за реальних людей. Про це попередила Канадська королівська кінна поліція (RCMP).

Здебільшого шахрай знайомиться з жертвою в застосунку для побачень або в соцмережах. Далі влаштовує короткі відеодзвінки, де підроблені обличчя й голос створюють переконливу фальшиву особистість.

«Дзвінки виглядають справжніми, і саме тому ці схеми працюють так ефективно», — каже сержантка Прія Сандху (Priya Sandhu) з відділу фінансових злочинів RCMP у Саррі (Surrey).

Коли довіра виникає, шахраї просять грошей. Як привід називають термінове лікування, заблокований банківський рахунок або вигідну інвестицію.

Поліція радить насторожитися, якщо:
— співрозмовник не може зустрітися наживо;
— дзвінок раптово обривається, коли попросити повернути голову;
— від вас вимагають криптовалюту або подарункові картки.

Тим, хто вже переказав гроші, потрібно негайно звернутися до банку. Також слід повідомити місцеву поліцію та Канадський антишахрайський центр (Canadian Anti-Fraud Centre).

Judge: Accuracy: the source says the 85 people "reported losing" and "so far this year"; the post is faithful on this. Minor slip: "Коли довіра виникає" is fine, but "термінове лікування" narrows "medical emergency" a little. "Здебільшого" is fine. The headline says "втратили", which drops the "reported" nuance. It is 10 words, so the length is OK. It is concrete, but "Діпфейк замість коханого" is a bit abstract and the headline is not very human. Language: "шахрай знайомиться" and "Коли довіра виникає" are slightly stiff. "Відділ фінансових злочинів" is acceptable. Glossary: the RCMP name is used correctly and woven in. Story: the lede is the number, which is good, and the quote is in a sensible place. The post ends with advice on what to do, which is useful. It has no angle for Ukrainians in Canada, such as dating-app use or language barriers. It also has no "what's next" beyond the advice, and the lede is a bit heavy because it spells out the number in words. Minor point: the post does not mention that the Canadian Anti-Fraud Centre is a federal body, which is fine because the source doesn't say so.

### ucc-mentorship

**120 наставників в Едмонтоні допоможуть новоприбулим українцям не марнувати місяці на помилки**

В Едмонтоні запустили програму наставництва для українців, які приїхали до Канади за програмою CUAET. Її започаткувала Альбертська провінційна рада Конгресу українців Канади (КУК). Новоприбулим допомагатимуть 120 волонтерів.

Наставники — здебільшого українці Канади, які працюють у кваліфікованих робітничих професіях, медицині та інженерії.

Кожен новоприбулий зустрічається зі своїм наставником щонайменше двічі на місяць упродовж шести місяців. Наставник допомагає шукати роботу, визнавати кваліфікацію, орендувати житло й заповнювати урядові форми.

«Багато хто приїхав із сильними навичками, але не знає, як тут усе влаштовано, і ніхто цього не пояснює. Наставник заощаджує місяці спроб і помилок», — каже координаторка програми Галина Мороз (Halyna Moroz).

Програму фінансує приватний фонд Prairie Bridges Foundation із Калгарі. Він пообіцяв виділити на неї 250 тисяч доларів упродовж двох років.

Заявки приймають і від новоприбулих, і від охочих стати наставниками — до 15 січня. Наступного року рада планує поширити програму на Калгарі, якщо вистачить коштів.

Judge: Accuracy: all facts, numbers, dates and the glossary names match the source. Language: mostly natural, but "урядові форми" is a slightly literal calque (better "державні формуляри/бланки"). The Latin "(Halyna Moroz)" after the name is unnecessary. Usefulness: clear and concrete, but the 120 volunteers are repeated in the headline and the lede, and the post doesn't say where to apply (the source doesn't either). Headline: exactly 12 words and about the stakes (months lost to mistakes), but it is a bit promissory ("допоможуть") and the program's sponsor and organizer are not in it. Story: opens with a number rather than a person or a problem. The strongest quote comes late, after procedural details. The ending is good: it covers the deadline and the Calgary expansion plans.

### ircc-cuaet-pr

**Українцям із CUAET відкриють шлях до PR, але лише для 10 000 заяв**

Міністерство імміграції, біженців і громадянства Канади (IRCC) оголосило в четвер новий шлях до постійного резидентства (PR) для українців, які приїхали за програмою CUAET. З 2 березня відомство прийматиме до 10 000 заяв. Конгрес українців Канади (КУК) вважає цей ліміт замалим: з 2022 року за програмою приїхали понад 300 000 українців.

Подати заяву зможуть ті, хто після приїзду за CUAET пропрацював у Канаді на повну ставку щонайменше рік. Потрібен також результат мовного тесту не нижче CLB 5 з англійської або NCLC 5 з французької. Родичів, які перебувають у Канаді, можна включити до тієї самої заяви.

Є ще одна умова. Хто подається поза Квебеком, мусить мати намір оселитися поза межами провінції: Квебек сам відбирає іммігрантів.

КУК привітав рішення міністерства. За даними конгресу, десятки тисяч приїжджих із програми досі мають тимчасовий статус.

Посібник із подання заяв і перелік потрібних документів міністерство обіцяє опублікувати за два тижні до відкриття прийому.

Failed checks: form: title too long

Judge: Accuracy: facts match (10,000, March 2, CLB/NCLC 5, one year full-time, Quebec, two weeks). Minor slips: "Конгрес українців Канади... вважає ліміт замалим" is fine, but "приїжджих" and "відбирає іммігрантів" are slight paraphrases. The source says the one-year work must be in Canada after arrival, which is covered. The CUAET program name is not expanded or described on first mention (the glossary only requires "програма CUAET", but readers may need context). The "up to 10,000 applications" is correctly stated.
Language: mostly natural. "мусить мати намір оселитися поза межами провінції" is a bit clunky. "приїжджих із програми" is awkward. "Хто подається" is colloquial. "ліміт замалим" is acceptable but informal.
Headline: 11 words, within limit, and it includes the tension (path vs. cap), but it is somewhat procedural. It uses "PR" and "CUAET" bare, with no description. It does not mention the reaction of КУК or the people affected.
Story: the lede is a decent summary, but the Congress's reaction is split across the text. The criticism is in the first paragraph, but the "welcomed" part comes later, which fragments the quote and reaction. The post does not state clearly why it matters to the readers. The "tens of thousands on temporary status" is separated from the cap argument, so the central tension (10,000 spots against tens of thousands waiting) is never made explicit. The ending on the guide publication is a good "what's next" but is thin. Quebec paragraph is the awkward "Є ще одна умова" filler. No direct quote is used (the source has none).

### statcan-population

**Населення Канади майже не зросло: тимчасових резидентів поменшало на 65 тисяч**

Населення Канади в третьому кварталі зросло лише на 0,2 % — це найповільніший приріст для цього періоду від 2020 року. Про це в середу повідомило Статистичне управління Канади (Statistics Canada). За оцінкою агентства, 1 жовтня в країні налічувалося 41,7 млн мешканців.

Приріст майже повністю забезпечили люди, які отримали постійне резидентство (PR). Кількість непостійних резидентів, серед яких іноземні студенти й тимчасові працівники, скоротилася на 65 тисяч.

Спад настав після того, як федеральний уряд протягом останніх двох років запровадив обмеження на видачу дозволів на навчання та змінив програми тимчасової праці. В Оттаві кажуть, що хочуть зменшити частку тимчасових резидентів у населенні.

Економісти зазначають, що повільніше зростання населення послабить тиск на ціни оренди у великих містах. Водночас воно може загострити нестачу працівників у медицині та будівництві.

Між провінціями різниця помітна. Найшвидше зросло населення Альберти — на 0,5 %. В Онтаріо та Британській Колумбії приріст не сягнув і 0,1 %.

Judge: Accuracy: facts and numbers match. Minor issues: "Приріст майже повністю забезпечили люди, які отримали постійне резидентство" is acceptable. The headline "майже не зросло" is a slight overstatement of 0.2% growth, though not wrong. Ontario/BC "less than 0.1%" is rendered correctly.
Language: mostly natural. "поменшало" is colloquial for a headline. "Спад настав" is stilted. "Між провінціями різниця помітна" is filler. "В Оттаві кажуть" is fine.
Headline: neutral and summary-like, and "майже не зросло" slightly exaggerates. It does not state the tension (fewer temporary residents versus relief on rents and worse labour shortages). It is 11 words, so the length is OK.
Usefulness/story: a correct retelling in the original order. The lede is a plain statistic, with no focus on why it matters to Ukrainians in Canada, such as temporary residents like students and workers, or rents. There is no forward-looking ending, and the post ends on provincial data. The glossary term for PR is used, but "Statistics Canada" appears in the correct form. No quotes in the source, none invented.

### akwesasne-policing

**Поліція могавків Аквесасне отримає $12 млн, новий відділок і вісьмох офіцерів**

Рада могавків Аквесасне (Mohawk Council of Akwesasne) і Провінційна поліція Онтаріо (OPP) підписали п'ятирічну угоду про поліцейську службу на 12 млн доларів. Про це рада повідомила в понеділок. За словами головної вождині Лори Бенедикт (Laura Benedict), документ визнає поліцію могавків тими, хто першими реагує на події в громаді.

Поліцейська служба могавків Аквесасне (Akwesasne Mohawk Police Service) і OPP спільно патрулюватимуть річку та шосе поблизу громади. Вона розташована на межі Онтаріо, Квебеку і штату Нью-Йорк.

Гроші підуть на новий поліцейський відділок на острові Корнуолл (Cornwall Island) та навчання восьми нових офіцерів.

«Наші офіцери знають ці води й ці родини. Ця угода дає їм ресурси, щоб виконувати свою роботу», — сказала Бенедикт.

У OPP уточнили, що влітку спільні патрулі зосередяться на боротьбі з контрабандою та безпеці на воді.

Judge: Accuracy: mostly faithful. Minor issues: "головної вождині" for Grand Chief is acceptable. "Офіцерів" is fine. The headline says the police "will receive" $12M, but the source says the money comes under the agreement and doesn't state that the police alone get it. Headline is also 13 words, over the 12-word limit.
Language: generally natural. "Першими реагує" is a bit awkward; "перші, хто реагує на події" or "перші на місці події" would be better. "Поліція могавків" in the headline is acceptable. "Спільно патрулюватимуть… Вона розташована" has an unclear antecedent (the community vs the police service). "Мовою мають бути могавки" as a glossary term is applied correctly. "Зосередяться на боротьбі з контрабандою" is okay.
Usefulness: it doesn't say why this matters to Ukrainians in Canada. The post is a plain retelling and has no context on what's next, such as when the station is built or when patrols start. The source doesn't give these details, so this is a limit of the source, but the post doesn't try to find an angle.
Headline: it is a neutral list of the deal's items. It has no tension or human angle, such as the quote that officers know these waters and families. It also doesn't say what Akwesasne is. It is 13 words, over the limit.
Story: the lede is a procedural summary, not a strong opening. The strongest quote is placed late. The ending is a detail from OPP, not what's next, and there is no clear order. Glossary use is correct: OPP is given in the required form on first mention, though the English name for the council is added in brackets, which is fine.

### quebec-museum

**Катерина Лисенко: «Харків — місто світла, студентів і музики»**

Художниця Катерина Лисенко (Kateryna Lysenko) народилася в Харкові й живе в Монреалі з 1998 року. Її виставка стане першою в оновленому Музеї сучасного мистецтва Монреаля (Musée d'art contemporain de Montréal). Для відвідувачів музей знову відчиняє двері в суботу.

Виставка охоплює 60 робіт. Серед них — серія великих полотен, які Лисенко створила після поїздки до рідного міста 2023 року.

На попередньому перегляді в четвер художниця пояснила, як хоче показати Харків. «Я хотіла, щоб люди побачили Харків як місто світла, студентів і музики, а не лише як місце з новин», — сказала вона.

Реконструкція будівлі музею в комплексі Place des Arts тривала чотири роки й коштувала 40 млн доларів. Тепер у музеї на 2000 квадратних метрів більше виставкової площі. З'явилися також новий вхід з боку вулиці Сент-Катрін (Sainte-Catherine) і безкоштовна публічна тераса.

Вхід до музею безкоштовний у першу неділю кожного місяця. Виставку Лисенко можна відвідати до 12 квітня."

Failed checks: reviewer: Заголовок незрозумілий без контексту. Читач, який не знає історії, не дізнається ні про музей, ні про його відкриття, ні хто така Лисенко. Дієслова немає. Цитату скорочено: у джерелі вона звучить як «а не лише як місце з новин», а в заголовку стала простим твердженням «Харків — місто світла, студентів і музики». Це спотворює зміст і прибирає напругу історії: Харків як не лише новини про війну. Заголовок має назвати художницю з Харкова, відкриття оновленого музею та її бажання показати рідне місто інакше.; Головна думка історії схована. Вступ розповідає про біографію художниці та суботнє відкриття. Послання про Харків як місто світла, студентів і музики з'являється лише в третьому абзаці. Його варто винести в початок тексту.

Judge: Facts all match the source. Problems: (1) A stray closing quotation mark at the end of the post. (2) The headline is a good human quote, but it doesn't say that the museum is reopening, so the context is missing. (3) The lede starts with the artist's biography and the museum reopening comes second, so the news is a bit muddled. The quote comes after the reopening details. (4) The ending is a list of practical details (free Sundays, closing date) and not a real "what's next". (5) The currency of the 40 million is not specified, but the source doesn't specify it either. (6) The wording is mostly natural, but "Для відвідувачів музей знову відчиняє двері" is slightly stiff. It also doesn't say "survey" or "retrospective" for the exhibition.

### cra-ccb-tips

**Канадська допомога на дітей зупиниться без декларації, навіть якщо доходу не було**

Агенція доходів Канади (CRA) нагадує: родини, які торік не мали доходу, усе одно повинні подати податкову декларацію до 30 квітня. Інакше виплати канадської допомоги на дітей (CCB) припиняться.

Розмір допомоги щороку в липні перераховують за чистим доходом родини за попередній рік. Якщо в агенції немає декларацій обох батьків, виплати зупиняються, доки декларації не подадуть і не опрацюють. Максимальна допомога на дитину до шести років нині становить 8157 доларів на рік.

Що можна зробити:
• Переконайтеся, що декларацію подали обоє батьків, навіть якщо хтось із вас торік не мав доходу.
• Не чекайте 30 квітня: що раніше подасте декларацію, то більше шансів, що її опрацюють до липневого перерахунку.
• Якщо ви ще не оформили CCB, подайте заявку через CRA My Account після отримання номера соціального страхування (SIN) або поштою з формами RC66 і RC66SCH.
• Якщо дохід невисокий, зверніться до громадських податкових клінік: волонтери допоможуть подати декларацію безкоштовно.

Judge: Accuracy: the source says "2026 income tax return" (odd, but the post drops the year and says "торік" – acceptable). "Максимальна допомога на дитину до шести років" is fine. Added advice "що раніше подасте, то більше шансів, що опрацюють до липневого перерахунку" is not in the source, but it is a reasonable general inference. The post says payments will stop "інакше" if the return isn't filed by April 30. The source says payments stop in July if there is no return, so the deadline link is slightly simplified. The post omits that payments stop in July specifically, in the lede. Form RC66SCH is correct, but the post doesn't say what it asks about. The "волонтери ... безкоштовно" claim matches the source. The post does not say the clinics are for people with modest incomes only, though it does say "якщо дохід невисокий". Headline: "Канадська допомога на дітей зупиниться без декларації, навіть якщо доходу не було" is 11 words, states the stakes, and CCB is described. But it is a bit of a flat reminder, and it doesn't mention the July timing. Language: mostly natural. "Агенція доходів Канади" is correct. "Нині становить" is fine. "оформили CCB" is slightly bureaucratic. "Що раніше подасте, то більше шансів" is OK. Story: the lede is the reminder and is clear, but it lacks the July date in the opening. It ends on a to-do list rather than what's next, and the first paragraph's "інакше виплати припиняться" repeats the second paragraph. There is no quote, which is fine since the source has none. The glossary use is right, but the CCB name is given in the headline without CCB in brackets, which is acceptable.

### health-canada-recall-tips

**Не годуйте немовлят сумішшю Maple Meadow: у трьох партіях може бути Cronobacter**

Міністерство охорони здоров'я Канади (Health Canada) просить батьків припинити користуватися трьома партіями сухої дитячої суміші Maple Meadow. Вона може бути заражена бактерією Cronobacter. Годувати нею немовлят не можна.

Йдеться про банки по 800 грамів із датою «найкраще до» у червні 2027 року. Їх продавали в продуктових крамницях і аптеках по всій Канаді. Коди партій надруковані на денці кожної банки. Про випадки захворювання поки не повідомляли.

Інфекція Cronobacter трапляється рідко, але може бути небезпечною для новонароджених, особливо для недоношених дітей і малят з ослабленим імунітетом. Її ознаки — гарячка, поганий апетит, незвичний плач і сильна кволість. Якщо після суміші в дитини з'явилися такі симптоми, одразу телефонуйте лікареві або на номер 811.

Придбану суміш можна повернути до крамниці, де її купили, і отримати гроші назад.

Що можна зробити:
• Переверніть банку Maple Meadow, яка є вдома, знайдіть код партії на денці й порівняйте його з кодами у повідомленні Health Canada про відкликання.
• Поставте відкликану банку окремо від іншого дитячого харчування, доки не віднесете її до крамниці.
• Якщо дитина вже пила цю суміш, стежте за її станом і за перших тривожних ознак телефонуйте лікареві або на 811.
• Перш ніж купувати дитячу суміш, перевіряйте на сайті Health Canada, чи її немає серед відкликаних.

Judge: Accuracy: the body text matches the source. The "Що можна зробити" list has small additions. It says to compare the code with the codes in the Health Canada recall notice. The source gives no lot codes or notice. It also says to check the Health Canada website before buying. That is general advice, but it names a resource the source doesn't mention. Neither is clearly wrong, so I took one point off.
Language: mostly natural. "Придбану суміш" is slightly stiff. "Телефонуйте лікареві" is fine. "Малят з ослабленим імунітетом" is acceptable. "Поганий апетит" is a loose rendering of "poor feeding". Minor issues only.
Headline: it is 11 words and accurate, and it is an imperative warning. But the brand name Maple Meadow is left undescribed, and the headline is more a procedural notice than a story about stakes. "Cronobacter" is also not explained. The headline is correct but flat.
Story: the lede is a direct instruction. It is clear and practical, but it never gives the key number up front, such as three lots or best-before dates in June 2027. It ends on advice rather than what happens next. Some padding: "Годувати нею немовлят не можна" repeats the headline, and the action list partly repeats the body text (the 811 advice appears twice). The glossary name is used correctly on first mention.

### region-quebec-story

**Ліміт на дитсадки в Квебеку лишається, хоча в черзі 33 тисячі дітей**

Чи може провінція стримувати зростання мережі субсидованих дитячих садків, коли на місце чекають близько 33 тисяч дітей? Апеляційний суд Квебеку (Quebec Court of Appeal) відповів ствердно. У рішенні, ухваленому в четвер одностайно, він залишив чинним правило: не більше 2000 нових дозволів на субсидовані дитсадки на рік. Про кількість дітей у черзі йдеться за даними міністерства у справах сімей.

Правило оскаржила коаліція батьківських організацій. Вона стверджувала, що ліміт несправедливий щодо сімей новоприбулих, адже саме вони частіше опиняються в списках очікування.

Суд із цим не погодився. Він визнав, що провінція має право сама планувати, як розвивати мережу дитячих садків.

Коаліція ще може продовжити справу. Її юрист Марк-Андре Тремблей (Marc-André Tremblay) повідомив, що клієнти розглядають апеляцію до Верховного суду Канади. Подати її можна протягом 60 днів.

Failed checks: facts: missing: 3[-–—:]0|одноголосно|трьох суддів|троє суддів|усі троє

Judge: Accuracy: "ухваленому в четвер одностайно" is fine (3-0), but "Подати її можна протягом 60 днів" is stated as a flat fact. The source only says the lawyer mentioned a 60-day deadline, so that is a slight reframing. "Клієнти розглядають" is acceptable. The sentence "Про кількість дітей у черзі йдеться за даними міністерства" is clumsy, though correct. Calling the wait list "в черзі" is OK. Language: mostly natural. "Тремблей" is a questionable transliteration; "Тремблé/Трамбле" is more standard for Quebec French names. "Відповів ствердно" is a bit stiff. "Дитсадки" is colloquial for a news text. The sentence "Суд із цим не погодився" is fine. Headline: it has tension (cap stays despite 33,000 waiting), is within 12 words, and is true. It is slightly procedural and does not mention newcomer families, which is the human angle. Story: the rhetorical-question lede is acceptable but not a strong person-focused or number-focused opening. There is no "why it matters" for Ukrainian newcomers in Canada, even though the newcomer angle is directly relevant. It has no court quote. The ending on next steps is good. The English name in parentheses is acceptable. The post is a decent retelling but not publishable as is.

### whole-story

**Учні з двома роботами втрачають вечірні курси англійської у Вінніпезі**

Куди йти вчити англійську тим, хто вдень працює, а вільний лише ввечері? Це питання постало перед учнями вечірніх курсів у Вінніпезі: агенція підтримки іммігрантів Prairie Welcome Centre припиняє їх 31 березня.

Причина — зміна в розподілі федеральних коштів на підтримку новоприбулих. Грант агенції цього року скоротився на 18%. Денні курси й семінари з пошуку роботи тривають.

Вечірні заняття відвідували переважно ті, хто вдень зайнятий на роботі. Виконавча директорка агенції Лена Гарт (Lena Hart) каже:

«Це студенти, які мають по дві роботи й дітей удома. Саме їх ми й втратимо».

Торік агенція допомагала близько 2400 новоприбулим. Приблизно 1100 із них приїхали з України за програмою CUAET, і близько 300 із цієї групи ходять саме ввечері.

Тим, кого це стосується, агенція пропонує два шляхи: перейти на онлайн-курс, який веде провінція, або стати в список очікування на денні групи.

Реєстрація на онлайн-курс відкривається 3 березня, а заняття почнуться 7 квітня.

Judge: Accuracy: the headline generalises ("students with two jobs") when the source says the evening classes are used mostly by people who work during the day, and the two-jobs line is Hart's description of those who will be lost. The post also says the agency "offers" two options. The source only says students can move to the online class or ask to be put on the waiting list. Language: "учні" is slightly off for adult learners ("слухачі" or "студенти" is better). "стати в список очікування" is clumsy ("потрапити до списку очікування" or "записатися"). "Тим, кого це стосується" is a bit bureaucratic. The rest reads naturally, and CUAET follows the glossary. Usefulness and story: the lede is a rhetorical question, not the concrete fact or number. The Ukrainian angle (about 300 CUAET arrivals attend evening classes) is buried mid-text and not tied to the headline. The ending is a bare list of dates, which is fine as "what's next". The post does not say whether the online class is in English or whether a waiting-list place is guaranteed, but the source doesn't say either. Headline: human and within 12 words, but it doesn't name the cause (the funding cut) or signal the Ukrainian relevance.

### headline-key-idea

**«Я не хочу ваших 2000 доларів»: фермерка відмовляє будівникам залізниці**

«Я не хочу ваших 2000 доларів. Ця ферма в моїй родині вже 110 років», — каже Рут Кімбол (Ruth Kimball), фермерка з околиць Маркдейла (Markdale). Новий запит компанії Northline вона не підписала.

Власники землі в окрузі Ґрей (Grey County) отримують листи, у яких Northline просить пустити на їхні ділянки бригади геодезистів. Це федеральна компанія, створена, щоб спланувати й збудувати пасажирську залізницю Овен-Саунд (Owen Sound) — Торонто. У компанії пояснюють, що польові дослідження потрібні для вибору маршруту. За доступ пропонують 2000 доларів.

Група мешканців Stop the Northline Route, яка виступає проти проєкту, стверджує, що деяким власникам пропонували до 8000 доларів. У Northline наголошують: власники можуть відмовитися, а без письмового дозволу дослідження не проводитимуть. З питаннями можна звернутися до земельного офісу компанії.

Що можна зробити:
• Уважно прочитайте лист і не підписуйте дозвіл одразу, доки не зрозумієте всі умови.
• Підготуйте питання до земельного офісу компанії Northline: які ділянки обстежуватимуть, коли і хто відповідає за можливу шкоду.
• Збережіть листи й запишіть, що саме вам пропонують і на яких умовах.
• Перед підписом порадьтеся з юристом, який працює з нерухомістю.

Failed checks: names_kept: wrong form: Це федеральна компанія

Judge: Accuracy: "до 8000 доларів" is slightly off. The source says "as much as $8,000", so this is fine. The headline calls Northline "будівники залізниці". It is the planner and builder, so that is acceptable, but the headline generalises a single farmer's refusal ("фермерка відмовляє"). The post says she "didn't sign the new request", which the source supports only as "has not signed". Several things are not in the source: the "new request" framing for Kimball, and the lawyer advice. Also, Northline and Stop the Northline Route are left in Latin script and the group is not translated. The headline does not name the company, but "будівники залізниці" describes it, which is fine. The headline is 8 words and conveys the human reaction. The "Що можна зробити" list is generic and safe, with no invented specifics. The question list ("who is liable for damage") is reasonable general advice. Language: "Овен-Саунд" is fine. "Земельний офіс" is a literal rendering of "land office". "Пустити на ділянки бригади" is slightly colloquial. The lede opens with the quote, which is strong, but the story ends with advice rather than what is next. The advice list is somewhat padded (4 points, partly repetitive). The story does not say the letters are a new round, and the Kimball detail is thin, since the source gives no more.

