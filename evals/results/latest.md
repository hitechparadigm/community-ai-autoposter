# Evaluation results

2026-12-13 · model `claude-sonnet-5-5` · prompts `56df87f4` · 12/12 posts written · 0/1 bad sources held back · **1/13 passed every check** · 128 Claude calls · $1.69 ($0.141 per post)

| Check | Pass rate |
| --- | --- |
| facts | 100% |
| glossary | 100% |
| people | 100% |
| names_kept | 92% |
| language | 100% |
| form | 92% |
| reviewer | 92% |
| grounded | 100% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 4.00 |
| language | 4.08 |
| usefulness | 3.42 |
| headline | 3.50 |
| story | 3.08 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ucc-mentorship | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| ircc-cuaet-pr | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | 4/4/3 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| quebec-museum | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| cra-ccb-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/5/3 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| guard-wrong-source | ❌ guard: written | | | | | | | | |
| region-quebec-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| headline-key-idea | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ❌ | ✅ | 3/4/3 |

## Details

### min-wage-mb

**Мінімальна зарплата в Манітобі зросте до 16,50 долара з 1 жовтня**

Мінімальна зарплата в Манітобі збільшиться на 65 центів і з 1 жовтня становитиме 16,50 долара на годину. Про це у вівторок повідомив уряд провінції.

Підвищення прив'язане до рівня інфляції в провінції — цього вимагає закон, ухвалений 2023 року. За словами міністра праці Манітоби Деніела Моро (Daniel Moreau), мінімальну зарплату отримують близько 40 тисяч працівників, здебільшого в роздрібній торгівлі та сфері харчування.

«Родини й досі відчувають, як дорого коштують продукти та житло, а ця зміна дає змогу зарплатам іти в ногу з цінами», — сказав Моро на пресконференції у Вінніпезі.

Торгово-промислова палата Манітоби (Manitoba Chambers of Commerce) зазначила, що малий бізнес візьме ці витрати на себе. Водночас вона попросила уряд у наступні роки повідомляти роботодавців про зміни завчасніше. За словами представників палати, багато її членів і так платять вище мінімуму, щоб залучати працівників.

Ставка в Манітобі залишиться нижчою, ніж у Британській Колумбії, але вищою, ніж у Саскачевані.

Від 1 жовтня роботодавці мають платити за новою ставкою за всі відпрацьовані години, зокрема студентам і працівникам, які працюють неповний день."

Judge: Accuracy: facts, numbers, names and dates match the source. One small distortion: "Chambers said small business will absorb the change" is rendered as "візьме ці витрати на себе", which adds the word "costs" and is slightly more than the source says. Also "Торгово-промислова палата Манітоби" is an acceptable rendering of the name, and the bracketed English name is fine. A stray closing quotation mark at the end of the post.
Language: mostly natural. "у сфері харчування" is slightly clumsy for food service (better "у сфері громадського харчування"). "іти в ногу з цінами" is fine. "працівникам, які працюють неповний день" repeats the root and is a bit awkward. "Про це у вівторок повідомив уряд" is OK.
Headline: clear, has a subject, a verb and the number, and is under 12 words. It could be slightly more concrete about whom it affects (about 40,000 workers), but it is a proper news headline.
Story: a correct and well-ordered retelling with the minister's quote and the business reaction. The lede is just the raw fact; it does not open with the people affected (40,000 workers) and does not tell Ukrainian readers in Canada why it matters to them (for example, that newcomers often work in these sectors, though that would need care to avoid inventing). The ending is a procedural detail rather than what comes next. It is a retelling rather than a newsroom piece.

### rcmp-deepfake

**85 жителів Метро-Ванкувера втратили 2,3 млн доларів через романтичні шахрайства з дипфейками**

Канадська королівська кінна поліція (RCMP) повідомила, що 85 жителів Метро-Ванкувера від початку року втратили через романтичні шахрайства загалом 2,3 млн доларів. Аферисти видавали себе за реальних людей за допомогою відео, створеного штучним інтелектом.

Здебільшого шахрай знайомиться з жертвою в застосунку для побачень або в соцмережах. Потім вони спілкуються в коротких відеодзвінках, де дипфейкове обличчя і голос роблять вигадану особу переконливою.

Коли жертва починає довіряти співрозмовнику, той просить грошей. Шахраї посилаються на термінову медичну допомогу, заблокований банківський рахунок або вигідну інвестицію.

«Ці дзвінки виглядають справжніми, і саме тому такі шахрайства настільки ефективні», — сказала сержантка Прія Сандху (Priya Sandhu) з відділу фінансових злочинів RCMP у Серрі (Surrey).

Ознаки обману, на які вказує поліція:
— партнер не може зустрітися наживо;
— дзвінок раптово обривається, коли просять повернути голову;
— співрозмовник просить криптовалюту або подарункові картки.

Тим, хто вже переказав гроші, радять негайно звернутися до банку. Також слід повідомити місцеву поліцію та Канадський антишахрайський центр (Canadian Anti-Fraud Centre).

Judge: Accuracy: mostly faithful. Minor: "Аферисти видавали себе за реальних людей" and "шахраї посилаються на..." are close to source; "Коли жертва починає довіряти... той просить грошей" fine. "Тим, хто вже переказав гроші" fine. "Здебільшого шахрай знайомиться" ok. The word "сержантка" is fine. Slight issue: the source says "in the region" and "so far this year" - kept. Nothing invented, but the lede restates the headline nearly verbatim (repetition). Headline: 15 words, exceeds the 12-word limit; also long and heavy with "через ... з дипфейками" chain; "RCMP" absent as the named subject, so no verb-led subject (RCMP reported); should be shortened, e.g. "У Метро-Ванкувері 85 людей втратили 2,3 млн доларів через шахраїв із дипфейками". Language: generally natural; "Аферисти", "наживо" okay; "Метро-Ванкувер" acceptable; "вигадану особу" slightly stiff; "зустрітися наживо" fine. Story: correct retelling in source order, but lede duplicates headline, opens with the agency rather than a person/number-driven hook, the key quote is placed mid-story and is generic, no "what next"/practical closing beyond the source advice; no explicit relevance for Ukrainian readers (not required but not added). Advice list ends the piece appropriately but there is no "Що можна зробити" framing; the closing sentence is serviceable.

### ucc-mentorship

**В Едмонтоні 120 волонтерів стануть наставниками для українців за програмою CUAET**

Провінційна рада Альберти Конгресу українців Канади (КУК) запустила в Едмонтоні програму наставництва для українців, які приїхали за програмою CUAET. Новоприбулим допомагатимуть 120 волонтерів-наставників.

Більшість наставників — канадські українці, які працюють у кваліфікованих робітничих професіях, охороні здоров'я та інженерії.

Кожен наставник зустрічається зі своїм підопічним щонайменше двічі на місяць протягом шести місяців. Він допомагає шукати роботу, визнавати кваліфікацію, орендувати житло та заповнювати урядові формуляри.

Потребу в такій підтримці пояснює координаторка програми Галина Мороз (Halyna Moroz).

«Багато людей приїхали з сильним фахом, але не знають, як тут усе влаштовано, і ніхто їм цього не пояснює, — сказала вона. — Наставник заощаджує місяці спроб і помилок».

Програму фінансує приватний фонд Prairie Bridges Foundation з Калгарі. Він виділив на неї 250 тисяч доларів на два роки.

Заявки від новоприбулих і від охочих стати наставниками приймають до 15 січня. Наступного року рада планує поширити програму на Калгарі, якщо вистачить коштів.

Judge: Accuracy: "кваліфікованих робітничих професіях" for "trades" is a slight interpretation (acceptable, but "trades" is better rendered as "будівельні та технічні ремесла/ремісничі професії"). Facts, numbers and deadline match the source. The "Halyna Moroz" Latin spelling in brackets is unnecessary. The "120 volunteers" framing is faithful. Language: mostly natural; "формуляри" is a slightly calqued choice (better "форми/анкети"); "підопічний" is fine; "заощаджує місяці" is OK. "Потребу в такій підтримці пояснює..." is a clumsy bridge sentence. Glossary: the CUAET and КУК names are used correctly, but the headline doesn't mention the organizer and uses the bare "CUAET" without explanation. Headline: states the news, but is vague: it does not say who is launching it (КУК) and has no active verb about the launch ("стануть наставниками" is a future reading rather than "запустила"); the 120 mentors is the detail pushed, not the main news; 14 words in Ukrainian? It is about 12, borderline. Story: the lede repeats the 120 in two consecutive sentences (padding); the quote is placed with a weak lead-in; the practical info (how to apply: deadline) is at the end but gives no contact or where to apply, as the source has none; the funding detail precedes the next-step, which is fine. A correct retelling, but not a strong lede that opens with what changes for newcomers.

### ircc-cuaet-pr

**Канада прийматиме до 10 000 заяв на постійне резидентство від українців із CUAET**

Канада відкриє новий шлях до постійного резидентства (PR) для українців, які приїхали за програмою CUAET. Міністерство імміграції, біженців і громадянства Канади (IRCC) повідомило в четвер, що прийматиме до 10 000 заяв, починаючи з 2 березня. Посібник із подання та перелік потрібних документів міністерство обіцяє опублікувати за два тижні до цієї дати.

Заявники мають відповідати двом умовам. Перша — щонайменше рік досвіду роботи на повну ставку в Канаді, здобутого вже після приїзду за CUAET. Друга — мовний тест: не нижче CLB 5 з англійської або NCLC 5 з французької. До заяви можна включити членів родини, які перебувають у Канаді.

Окреме застереження стосується Квебеку. Хто подається поза його межами, той має й планувати жити поза Квебеком: провінція проводить власний відбір.

Конгрес українців Канади (КУК) привітав це рішення, але вважає ліміт надто низьким. За даними організації, від 2022 року за CUAET приїхали понад 300 000 українців, а десятки тисяч із них досі мають тимчасовий статус.

Відкриті питання:
▪️ Що чекає тих учасників CUAET, які не потраплять до 10 000 заяв, якщо десятки тисяч людей залишаються на тимчасовому статусі?
▪️ Як рахуватимуть заяви в межах ліміту і чи враховуватимуть членів родини, включених до заяви?
▪️ Що міститимуть посібник і перелік документів?
▪️ Які варіанти матимуть ті, хто живе в Квебеку або хоче туди переїхати?

Failed checks: form: title too long

Judge: Accuracy: facts match source (10,000, March 2, one year full-time work, CLB 5/NCLC 5, family, Quebec, UCC, 300,000, two weeks). Minor slip: "Quebec ... runs its own selection" is stated fine; "повідомило в четвер" okay. Small issue: the lede reads "до 10 000 заяв" fine, but "Хто подається поза його межами" is a slight over-simplification. The "Відкриті питання" section is not in the source and is padding/speculation; it repeats points and raises questions the source doesn't address (not invented facts, but weak). Headline: 13 words by count? "Канада прийматиме до 10 000 заяв на постійне резидентство від українців із CUAET" is about 12 words, OK, but CUAET is not described for readers and the subject is the country rather than IRCC; it is also slightly clumsy and lacks the March 2 date. Language: mostly natural; "Окреме застереження", "Хто подається ... той має й планувати" is a bit clumsy; "Конгрес українців Канади" in the glossary form (КУК) is fine; glossary: "програма CUAET" not used on first mention (only "за програмою CUAET", acceptable); the "міністерство імміграції Канади" short form not used. Story: lede is a correct retelling, burying the conditions; the ending is a list of questions rather than what's next (the guide publication two weeks before is placed in the lede). The criticism by KUК is not a quote. Ending with speculative questions rather than a clear next step.

### statcan-population

**Населення Канади в третьому кварталі зросло на 0,2%**

Це найповільніший приріст для третього кварталу з 2020 року. Про це в середу повідомило Статистичне управління Канади (Statistics Canada). Станом на 1 жовтня в країні налічувалося 41,7 млн людей.

Зростання майже повністю забезпечили нові постійні резиденти. Кількість тимчасових резидентів, зокрема іноземних студентів і тимчасових працівників, скоротилася на 65 тисяч.

Спад настав після того, як федеральний уряд за останні два роки обмежив видачу дозволів на навчання та змінив програми для тимчасових працівників. В Оттаві заявляють, що хочуть зменшити частку тимчасових резидентів у населенні.

Економісти зазначають, що повільніше зростання населення може послабити тиск на орендну плату у великих містах. Водночас воно може загострити нестачу працівників в охороні здоров'я та будівництві.

Серед провінцій найшвидше зростала Альберта — на 0,5%. В Онтаріо та Британській Колумбії приріст був меншим за 0,1%.

Judge: Facts match the source; the figures are correct. Problems: (1) "Спад настав після того, як..." implies a causal or sequential link more firmly than the source, which says "the decline follows" the caps. Minor. (2) The source says Ontario and BC grew by "less than 0.1 per cent"; "приріст був меншим за 0,1%" is correct. (3) The headline is plain but generic. It omits the main driver (fewer temporary residents) and says nothing about Canada's "slowest since 2020". It is acceptable at 9 words. (4) The post is a straight retelling. The lede is a bare number, and nothing says what this means for Ukrainians in Canada, such as CUAET holders or temporary workers. The "what's next" ending is missing; it stops at the provincial figures, which is a weak ending. (5) Glossary: "Статистичне управління Канади (Statistics Canada)" is used correctly. "Постійні резиденти" is used without the PR form, which is acceptable. (6) "Про це в середу повідомило" is fine. "Станом на 1 жовтня... налічувалося 41,7 млн людей" is fine. "Спад" would be more natural as "скорочення", but this is minor. (7) The source gives 41.7 million as the October 1 estimate; the post is faithful.

### akwesasne-policing

**Рада могавків Аквесасне та Провінційна поліція Онтаріо підписали угоду на $12 млн**

Рада могавків Аквесасне (Mohawk Council of Akwesasne) і Провінційна поліція Онтаріо (OPP) підписали п'ятирічну угоду про поліцейське обслуговування вартістю 12 млн доларів. Про це в понеділок повідомила рада.

Згідно з угодою, поліція могавків Аквесасне (Akwesasne Mohawk Police Service) і OPP спільно патрулюватимуть річку та шосе поблизу громади. Вона лежить на межі Онтаріо, Квебеку та штату Нью-Йорк.

Гроші підуть на будівництво нового відділку поліції на острові Корнуолл (Cornwall Island) і навчання вісьмох нових поліцейських.

Велика вождиня Лора Бенедікт (Laura Benedict) наголосила, що угода визнає поліцію могавків тими, хто першими реагує на події в громаді. «Наші офіцери знають ці води та ці родини. Це дає їм ресурси, щоб виконувати свою роботу», — сказала вона.

В OPP повідомили, що спільні патрулі зосередяться на боротьбі з контрабандою, а влітку — на безпеці на воді.

Judge: Accuracy: the source says the money pays for the new station and the training, but the post's "Гроші підуть на..." omits that the agreement also covers joint patrols, which is fine. "Лора Бенедікт" for "Laura Benedict" is acceptable. "Велика вождиня" for Grand Chief is acceptable. One slight issue: the post says the community "лежить на межі" the three jurisdictions, whereas the source says it "straddles the borders", which is close enough. The OPP is given as "Провінційна поліція Онтаріо (OPP)" in the headline but the full English name is not shown, which is fine per the glossary. The "$12 млн" is stated as 12 млн доларів, with no currency specified in the source beyond "$", so "доларів" is an unverified assumption (Canadian vs US).
Language: mostly natural. "поліцейське обслуговування" is a calque of "policing"; "хто першими реагує" is awkward and the grammar is off (should be "ті, хто першими реагує"/"перші, хто реагує"). "Вона лежить на межі" is clumsy. "Офіцери" is fine as a quote, though "поліцейські" would be more natural.
Headline: it is 14 words, over the 12-word limit. It uses a long, clumsy construction with the full organisation names, and it does not say what the agreement is for (policing, five years). "Угода" alone is vague, so a reader cannot tell at a glance that it is about policing.
Usefulness/story: the lede is a dry retelling of the source and does not open with a concrete change such as joint patrols, a new station or 8 new officers. There is no explanation of why this matters to Ukrainian readers in Canada, which is acceptable if honest, but nothing is said about what comes next. The post ends on the OPP detail, with no forward-looking close, and the order follows the source. The Mohawk Council's identity is not described, e.g. that Akwesasne is a Mohawk community. The quote is placed well.

### quebec-museum

**Музей сучасного мистецтва в Монреалі відкриється в суботу після реновації**

Музей сучасного мистецтва Монреаля (Musée d'art contemporain de Montréal) у суботу знову відкриється для відвідувачів після чотирьох років реновації вартістю 40 млн доларів. Першу виставку присвятили художниці Катерині Лисенко (Kateryna Lysenko). Вона уродженка Харкова і живе в Монреалі з 1998 року.

Будівля музею розташована в Place des Arts. Після ремонту там з'явилося ще 2000 квадратних метрів виставкових залів, новий вхід з боку вулиці Сент-Катрін (Sainte-Catherine) і безкоштовна публічна тераса.

Виставка Лисенко — огляд її творчості. У ній 60 робіт, серед них серія великих полотен, які художниця написала після поїздки до рідного міста 2023 року.

На попередньому показі в четвер Лисенко пояснила, який Харків хоче показати відвідувачам:

«Я хотіла, щоб люди побачили Харків як місто світла, студентів і музики, а не лише як місце з випусків новин».

Виставка триватиме до 12 квітня. Вхід до музею безкоштовний у першу неділю кожного місяця.

Judge: Accuracy: facts match the source; the only slip is "Першу виставку" (source says "opening exhibition"), and "вартістю 40 млн доларів" leaves the currency unspecified (the source says "$40-million" without saying which dollars), so it is fine but not exact. Not an error, but worth noting: "Сент-Катрін" is a reasonable transliteration.
Language: mostly natural. "Реновації" is acceptable but "ремонту" is used later. "2000 квадратних метрів" should be "2000 квадратних метрів" with a non-breaking space or "2 тис.". "Місце з випусків новин" is a slightly awkward calque of "place on the news"; "з новин" would be more natural. "Уродженка Харкова" and "відкриється" are fine.
Usefulness: it gives the key facts, including the end date and the free Sunday. It does not say which Sunday-free admission is relevant to Ukrainians, and it has no practical details such as the address or price. It does not explain why this matters to Ukrainians in Canada, although the Kharkiv link is a natural angle.
Headline: clear and neutral, with a named subject and a verb. It is 9 words. It omits the $40-million, four-year scale and the Ukrainian-born artist, who is the hook for this audience. It is correct but plain.
Story: the lede is the reopening, and it does not lead with the Kharkiv-born artist, who is the angle for Ukrainian readers. The quote is placed well, but the story ends on a list of facts (admission), not on what is next. The order is mostly clear. It is a correct retelling, not a sharper story.

### cra-ccb-tips

**Сім'ї без декларації до 30 квітня втратять допомогу на дітей із липня**

Агенція доходів Канади (CRA) нагадує сім'ям: щоб без перерви отримувати канадську допомогу на дітей (CCB), податкову декларацію треба подати до 30 квітня, навіть якщо торік доходу не було.

Розмір допомоги щороку в липні переглядають на основі чистого доходу сім'ї за попередній рік. Якщо в CRA немає декларації обох батьків, виплати з липня припиняються. Їх поновлять, коли декларацію подадуть і обробять. Подати її безкоштовно можна через громадські волонтерські податкові клініки, які допомагають людям з невисокими доходами.

Новоприбулі, які ще не оформили CCB, можуть подати заявку через особистий кабінет CRA My Account після отримання номера соціального страхування (SIN) або поштою з формами RC66 і RC66SCH. Остання містить запитання про статус резидентства та доходи поза Канадою.

За даними агенції, максимальна допомога на дитину віком до шести років тепер становить 8157 доларів на рік.

Що можна зробити:
• Переконайтеся, що до 30 квітня декларацію подав кожен із батьків, навіть якщо торік доходу не було.
• Якщо ще не оформили CCB, спершу отримайте SIN, а потім подайте заявку через особистий кабінет CRA My Account.
• Можна подати заявку й поштою: заповніть форми RC66 і RC66SCH — друга містить запитання про статус резидентства та доходи поза Канадою.
• Якщо дохід невисокий, дізнайтеся, чи є поблизу громадська волонтерська податкова клініка, де допоможуть безкоштовно подати декларацію.

Judge: Headline says families "втратять" the benefit, which overstates the source: payments pause in July and resume once the return is filed and processed. It also doesn't say that both parents' returns are needed, and it doesn't name the CRA. The body is accurate, and the glossary names are used correctly and only once. The "Що можна зробити" list mostly repeats the body (the deadline, My Account, RC66/RC66SCH and the clinics appear twice), which is padding. The RC66SCH explanation is repeated word for word. The lede is a plain "CRA reminds" opening, not a strong hook. The post omits that the return is for 2026 and that payments are recalculated from last year's income. It has no forward-looking ending; it closes on a repeated list. No invented facts, and the list advice is safe.

### health-canada-recall-tips

**У Канаді відкликали три партії дитячої суміші Maple Meadow через бактерії**

Міністерство охорони здоров'я Канади (Health Canada) закликало батьків не використовувати три партії сухої дитячої суміші Maple Meadow. Вона може бути заражена бактеріями Cronobacter.

Відкликання стосується банок по 800 грамів. Їх продавали в продуктових магазинах і аптеках по всій країні. Найкраще вживати суміш до червня 2027 року, а коди партій надруковані на денці кожної банки. Про випадки захворювання досі не повідомляли.

Інфекція Cronobacter трапляється рідко, але для немовлят може бути серйозною, особливо для народжених передчасно або з ослабленим імунітетом. Симптоми — гарячка, відмова від їжі, незвичний плач і сильна млявість.

Годувати дітей відкликаною сумішшю не можна. Банку варто повернути до магазину, де її купили, і отримати гроші назад. Якщо після суміші в дитини з'явилися симптоми, одразу телефонуйте лікарю або на номер 811.

Що можна зробити:
• Перевірте вдома банки Maple Meadow по 800 грамів і зазирніть на денце — там код партії.
• Відкладіть такі банки окремо від іншої їжі, щоб ніхто випадково не приготував із них суміш.
• Не викидайте банки: віднесіть їх до крамниці, де купили, і попросіть повернути гроші.
• Якщо дитина пила цю суміш, стежте за її станом. За гарячки, відмови від їжі, незвичного плачу чи сильної млявості одразу телефонуйте лікарю або на 811.

Judge: Accuracy: the source says best-before dates are in June 2027; the post's "Найкраще вживати суміш до червня 2027" is fine. The "Що можна зробити" list adds "відкладіть окремо від іншої їжі", which is sensible and safe. But "Не викидайте банки" is not in the source. It is mostly harmless but is added advice. The "стежте за станом" item repeats the symptoms already given in the body, so it is padded. Language: "зазирніть на денце" is slightly colloquial; "крамниця" and "магазин" are used interchangeably; "найкраще вживати до" is an acceptable but slightly clumsy rendering of best-before. Headline: a clear subject and verb, 11 words, but it doesn't describe Maple Meadow as a brand, which is minor, and it lacks a "Health Canada" subject. Story: a correct retelling, but the lede is a standard agency-style statement. It doesn't open with the action the reader should take, such as checking the can bottom. The action is repeated three times (body, then list twice), which is repetitive. There is no forward-looking ending, since the post ends on the instruction. The lot codes are not given, and the source doesn't give them either, so it doesn't say where to find them beyond the can bottom.

### region-quebec-story

**Апеляційний суд Квебеку залишив чинним ліміт на нові дозволи для субсидованих дитсадків**

Апеляційний суд Квебеку (Quebec Court of Appeal) залишив чинним правило, за яким у провінції видають не більше 2000 нових дозволів на субсидовані дитсадки на рік. Троє суддів ухвалили рішення одноголосно. Його оприлюднили в четвер.

Правило оскаржила коаліція батьківських організацій. Вона стверджувала, що ліміт несправедливий щодо новоприбулих родин: за її словами, саме вони частіше потрапляють у списки очікування. Суд з цим не погодився й наголосив на іншому: провінція має право планувати розвиток мережі.

За даними міністерства у справах сімей, у списку очікування перебувають близько 33 тисяч дітей.

Адвокат коаліції Марк-Андре Тремблей (Marc-André Tremblay) повідомив, що його клієнти розглядають апеляцію до Верховного суду Канади. Подати її можна протягом 60 днів.

Judge: Accuracy: "ухвалили одноголосно" is a fair rendering of 3-0. "Подати її можна протягом 60 днів" is stated as a flat fact; the source says only that the coalition is considering an appeal "within the 60-day deadline", and does not say what the 60 days run from, so this is a slight overreach. "Тремблей" is acceptable, though "Тремблé" is the usual Ukrainian rendering of the French name, so the transliteration could be questioned. The court "наголосив на іншому" is an added framing and a mild distortion of "said the province has the right".
Language: mostly natural. "Квебек" in the headline is fine. "Дитсадки" is colloquial for subsidized daycare (CPE, "дитячі садки"), and it may mislead because Quebec's subsidized daycares are not kindergartens. "Залишив чинним правило" is a bit stiff. "Ухвалили рішення одноголосно" is OK.
Usefulness: it never explains why this matters to Ukrainian newcomers in Canada, although the source's newcomer point is relevant. It has no context on what the cap means for waiting lists, and there is no practical angle. The English name of the court is inserted in brackets, which is unnecessary.
Headline: has a named subject and a verb, and is about 12 words (a count of 12 is borderline). "Залишив чинним ліміт" is a bit clumsy. It reads fine, but "дитсадки" is imprecise.
Story: the lede is a plain retelling. It starts with the court, not with the people affected (33,000 children on the waiting list, newcomer families). The order is weak, with the 33,000 figure tacked on after the argument. There is no direct quote. The ending on the possible appeal is good.

### whole-story

**Вінніпезька агенція для новоприбулих припинить вечірні курси англійської 31 березня**

Вінніпезька агенція Prairie Welcome Centre, яка допомагає новоприбулим, припиняє вечірні курси англійської 31 березня. Причина — гроші: грант агенції цього року зменшився на 18% після зміни в розподілі федеральних коштів на послуги для іммігрантів. Денні курси й семінари з пошуку роботи триватимуть.

Вечірніми групами користувалися переважно ті, хто працює вдень. Виконавча директорка агенції Лена Гарт (Lena Hart) каже:

«Це студенти, які мають дві роботи й дітей удома. Саме їх ми й втратимо».

Торік агенція обслуговувала близько 2400 новоприбулих. Приблизно 1100 із них приїхали з України за програмою CUAET, а близько 300 цих людей ходять на вечірні заняття.

Студенти можуть перейти на онлайн-курс, який проводить провінція, або попросити внести їх до списку очікування на денні групи. Реєстрація на онлайн-курс відкривається 3 березня, заняття починаються 7 квітня.

Judge: Facts, numbers, dates and the CUAET glossary term all match the source, and nothing is invented. Weaknesses:
- Language: "обслуговувала" is a slightly bureaucratic calque. "Причина — гроші" is a bit colloquial for a news text. The lede repeats the headline almost word for word.
- Headline: plain and under 12 words, but it names neither the agency nor the Ukrainian angle.
- Story and usefulness: the Ukrainian angle (about 300 CUAET arrivals in evening classes) comes late, in the fourth paragraph. The CUAET figures read as a stat rather than a lead. The ending with registration dates is good and useful.

### headline-key-idea

**Компанія Northline, що планує залізницю Оуен-Саунд — Торонто, пропонує власникам 2000 доларів**

«Мені не потрібні ваші 2000 доларів. Ця ферма в нашій родині вже 110 років», — каже фермерка Рут Кімбол (Ruth Kimball) з околиць Маркдейла (Markdale) в окрузі Ґрей (Grey County). Пускати геодезистів на свою землю вона не погодилася.

Листи з проханням допустити геодезичні бригади знову надходять власникам ділянок в окрузі. Федеральна компанія Northline, створена, щоб спланувати й збудувати пасажирську залізницю Оуен-Саунд (Owen Sound) — Торонто, пояснює: польові дослідження потрібні, щоб обрати маршрут. За доступ компанія пропонує 2000 доларів.

Група жителів Stop the Northline Route, яка виступає проти проєкту, стверджує, що деяким власникам пропонували до 8000 доларів. У Northline наголошують: власники можуть відмовитися, а дослідження без письмової згоди не проводитимуть. З питаннями можна телефонувати до земельного офісу компанії.

Що можна зробити:
• Отримали лист від Northline — уважно прочитайте його й перевірте, що саме в ньому дозволено.
• Не погоджуйтеся усно: компанія вимагає письмового дозволу, тож усі домовленості фіксуйте на папері.
• Маєте запитання — зателефонуйте до земельного офісу компанії, запишіть, що вам відповіли, і збережіть листи.
• Якщо умови незрозумілі, порадьтеся з юристом з нерухомості, перш ніж щось підписувати.

Failed checks: names_kept: wrong form: Northline, що; reviewer: Заголовок містить підрядне речення («що планує залізницю…»), що суперечить правилам заголовків. Він також не каже, за що саме пропонують 2000 доларів (за допуск геодезичних бригад на землю в окрузі Ґрей), тож без тексту суть новини незрозуміла. Краще, наприклад: «Northline пропонує власникам в окрузі Ґрей 2000 доларів за допуск геодезистів».

Judge: Accuracy: "Пускати геодезистів вона не погодилася" is an inference; the source says only that she "has not signed". "Не погоджуйтеся усно: компанія вимагає письмового дозволу" is a mild extension of the source. "Нова хвиля листів" became "знову надходять", which is fine. The source says "some owners have been offered as much as $8,000", and the post keeps that wording and attributes it to the group, which is correct.
Headline: it is 13 words, which is over the 12-word limit. It leaves out the key point, that the letters ask for land access for surveys. It describes Northline only partly, as a company planning the railway, and does not say it is federal. "Пропонує власникам 2000 доларів" is vague about what the money is for. The Owen Sound spelling is inconsistent with the body text.
Language: mostly natural. "Земельний офіс" is a literal rendering of "land office". "Допустити геодезичні бригади" is slightly stiff. "Ґрей" is acceptable.
Story: the lede is the farmer's quote, which is good. The post does not say that the letters are the "new round" in the headline. It does not say what happens next. The "what to do" list is generic and partly repeats itself, with the phone call and the paper trail appearing twice. The advice to consult a real estate lawyer is reasonable. The line that the company "requires written permission" is stated correctly, but the list is padded.

