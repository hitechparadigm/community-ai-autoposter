# Evaluation results

2026-12-06 · model `claude-sonnet-5-5 (no brief)` · prompts `a913d4e6` · 12/12 posts written · 1/1 bad sources held back · **2/13 passed every check** · 107 Claude calls · $1.42 ($0.119 per post)

| Check | Pass rate |
| --- | --- |
| facts | 92% |
| glossary | 100% |
| people | 100% |
| names_kept | 83% |
| language | 100% |
| form | 100% |
| reviewer | 92% |
| grounded | 100% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 4.17 |
| language | 4.00 |
| usefulness | 3.58 |
| headline | 3.08 |
| story | 3.25 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ucc-mentorship | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ircc-cuaet-pr | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| quebec-museum | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/3 |
| cra-ccb-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| guard-wrong-source | ✅ guard: held back | | | | | | | | |
| region-quebec-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | 4/4/3 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| headline-key-idea | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |

## Details

### min-wage-mb

**Мінімалка в Манітобі зросте до 16,50 долара, бізнес просить попереджати раніше**

Від 1 жовтня мінімальна погодинна оплата праці в Манітобі становитиме 16,50 долара. Про це у вівторок оголосив уряд провінції.

Ставка зросте на 65 центів. Її прив'язано до рівня інфляції в провінції: такого правила вимагає закон, ухвалений 2023 року. За словами міністра праці Деніела Моро (Daniel Moreau), мінімальну зарплату отримують близько 40 тисяч працівників, здебільшого в роздрібній торгівлі та сфері харчування.

«Сім'ї й досі відчувають, як дорожчають продукти та оренда житла. Це коригування допомагає зарплатам іти в ногу з цінами», — сказав Моро на пресконференції у Вінніпезі.

Торгово-промислова палата Манітоби (Manitoba Chambers of Commerce) зазначила, що малий бізнес упорається зі зміною. Водночас вона попросила уряд у наступні роки повідомляти роботодавців про підвищення заздалегідь. За даними палати, багато її членів і так платять більше за мінімум, щоб залучити працівників.

Ставка в Манітобі залишиться нижчою, ніж у Британській Колумбії, але вищою, ніж у Саскачевані. Нову оплату роботодавці мають застосовувати до всіх відпрацьованих годин від 1 жовтня, зокрема для студентів і працівників на неповну ставку.

Judge: Accuracy: "small businesses would absorb the change" became "малий бізнес упорається зі зміною" (will cope). This shifts the meaning from bearing the cost to managing, so it is a minor distortion. The other facts match the source.
Language: Mostly natural. "Мінімалка" in the headline is colloquial. "працівників на неповну ставку" is clumsy and should be "з неповною зайнятістю" or "на неповній ставці". "Нову оплату" is a bit vague, and "ставку" is used for two different things.
Headline: Correct, about 10 words, and it includes the employers' request. It is still fairly procedural. It does not say who is affected, such as the roughly 40,000 workers, and the "business asks" angle is secondary.
Story: The lede is a plain announcement and puts the date first. The number of affected workers and the Moreau quote are placed well. The ending is a detail about employer obligations, not a clear "what's next". The post doesn't tell readers, including those working minimum-wage jobs, what the change means for them. It is a correct retelling but not a standout newsroom piece.

### rcmp-deepfake

**Дипфейк-«кохані» виманили 2,3 млн доларів у 85 жителів Великого Ванкувера**

Про втрати через романтичних шахраїв цього року повідомили 85 жителів Великого Ванкувера (Metro Vancouver). Загалом вони позбулися 2,3 млн доларів. Канадська королівська кінна поліція (RCMP) попереджає: аферисти видають себе за інших людей за допомогою відео, створеного штучним інтелектом.

Здебільшого шахрай знайомиться з жертвою в застосунку для побачень або в соцмережах. Потім вони спілкуються в коротких відеодзвінках. Обличчя і голос співрозмовника підроблені, тож фальшива особа здається справжньою.

«Дзвінки виглядають як справжні, і саме тому такі шахрайства дуже ефективні», — каже сержантка підрозділу фінансових злочинів RCMP у Саррі (Surrey) Прія Сандху (Priya Sandhu). За її словами, коли довіру здобуто, починаються прохання про гроші. Шахраї посилаються на термінові медичні витрати, заблокований банківський рахунок або вигідну інвестиційну пропозицію.

Поліція називає кілька тривожних ознак:
— співрозмовник не може зустрітися наживо;
— дзвінок раптово уривається, коли його просять повернути голову;
— від вас вимагають надіслати криптовалюту або подарункові картки.

Тим, хто вже переказав гроші, радять одразу звернутися до банку. Також про це треба повідомити місцеву поліцію та Канадський антишахрайський центр (Canadian Anti-Fraud Centre).

Judge: Accuracy: the headline says "виманили" (swindled), and "2,3 млн доларів" is fine, but the source says "lost", so this is a mild framing shift. The source also doesn't say the money was lost to deepfake "lovers" in every case, only "in most cases" the calls used deepfakes. The headline implies all 85 cases were deepfake. "Цього року" is correct ("so far this year"). "Радять одразу звернутися до банку" is fine. Sgt. Sandhu's quote is accurate. The glossary form "Канадська королівська кінна поліція (RCMP)" is used correctly.
Language: mostly natural. "Аферисти" is fine. "Позбулися" is fine. "Видають себе за інших людей" is slightly clumsy. "Здебільшого шахрай знайомиться" is a bit stiff. The dash list is acceptable. The sentence "Тим, хто вже переказав гроші, радять..." says "радять" where the source gives an instruction, which is a minor point.
Headline: 11 words, concrete, about people. It overgeneralises the deepfake claim to all 85 victims, and "Дипфейк-«кохані»" is slightly cryptic. It is decent but not a perfect headline.
Story: the lede is strong, with numbers first. The quote is placed well. The post ends with advice rather than what is next, and it has no "what next" element. There is no separate "Що можна зробити" section, though the advice is included at the end. Overall it is a correct retelling and close to publishable.

### ucc-mentorship

**Новоприбулим українцям в Едмонтоні 120 волонтерів допоможуть знайти роботу й житло**

Українці, які приїхали до Канади за програмою CUAET, тепер можуть отримати наставника. Провінційна рада Конгресу українців Канади (КУК) в Альберті запустила в Едмонтоні програму менторства. Наставниками стали 120 волонтерів, переважно канадці українського походження. Вони працюють у кваліфікованих робітничих професіях, медицині та інженерії.

Наставник зустрічається зі своїм підопічним щонайменше двічі на місяць протягом шести місяців. Він допомагає шукати роботу, визнавати кваліфікацію, орендувати житло та заповнювати урядові форми.

«Багато хто приїхав з гарним фахом, але не знає, як тут усе працює, а розповісти нікому. Наставник заощаджує місяці спроб і помилок», — пояснила координаторка програми Галина Мороз (Halyna Moroz).

Програму фінансує приватний фонд Prairie Bridges Foundation з Калгарі. Він виділив на неї 250 тисяч доларів на два роки.

Заявки від новоприбулих і від охочих стати наставниками приймають до 15 січня. Наступного року рада планує поширити програму на Калгарі, якщо вистачить коштів.

Judge: Accuracy: the facts and numbers match. Two minor points. The headline says the 120 volunteers will help find "житло", but the source says they help with renting, which is slightly narrower. "Кваліфікованих робітничих професіях" is a loose rendering of "the trades". Language: mostly natural. "Підопічний" is an acceptable choice. "Охочих стати наставниками" is fine. "Заощаджує місяці спроб і помилок" is a bit of a calque, and "з гарним фахом" is slightly off; "з вагомим досвідом" or "з професією" would be better. Headline: it is a neutral summary of the program rather than the key idea (skilled newcomers who don't know how things work here). It is 11 words, but it doesn't mention CUAET or the mentor program, and it has no stakes or human angle. Story: the lede is a procedural announcement. The strongest element, the quote about skills with no guidance, comes after the details instead of leading. The ending with the Calgary expansion is acceptable, but the January 15 deadline is buried mid-way and should be more prominent. The glossary is used correctly: CUAET appears as "програма CUAET", and КУК is given in full. The English name in brackets after Moroz is unnecessary. The text has no "what to do" section, which is fine.

### ircc-cuaet-pr

**Канада прийме лише 10 тисяч заяв на постійне проживання з програми CUAET**

Українці, які приїхали до Канади за програмою CUAET, зможуть подати заяву на постійне резидентство (PR) за новим шляхом. Міністерство імміграції, біженців і громадянства Канади (IRCC) прийматиме до 10 тисяч заяв від 2 березня.

Щоб претендувати на PR, потрібно мати щонайменше рік роботи на повну ставку в Канаді. Цей досвід слід здобути після приїзду за програмою CUAET. Ще одна умова — мовний тест: не нижче 5 за канадською шкалою (CLB 5 для англійської або NCLC 5 для французької).

До заяви можна включити членів родини, які перебувають у Канаді. Тим, хто подається поза Квебеком, треба мати намір жити за межами цієї провінції: Квебек відбирає іммігрантів самостійно.

Конгрес українців Канади (КУК) привітав рішення, але вважає, що ліміт замалий. З 2022 року за програмою CUAET до Канади приїхали понад 300 тисяч українців. За словами організації, десятки тисяч із них досі мають тимчасовий статус.

Посібник із подання заяви та перелік потрібних документів міністерство імміграції Канади оприлюднить за два тижні до відкриття прийому.

Failed checks: names_kept: wrong form: постійне проживання

Judge: Headline: "лише" is an editorial judgment; the source only attributes "cap too low" to the Ukrainian Canadian Congress. CUAET is left bare and not described (e.g. the emergency-travel program for Ukrainians). "Постійне проживання" deviates from the glossary term "постійне резидентство (PR)". "з програми CUAET" suggests the applications come from the program, which is slightly imprecise. It also doesn't convey the tension (10,000 places vs tens of thousands on temporary status). Body: facts match the source; "тим, хто подається поза Квебеком" is clumsy, and "Квебек відбирає іммігрантів самостійно" is a slight paraphrase. The lede is a procedural summary and not a stronger human or number contrast. The post has no direct quote. The 300,000 vs 10,000 contrast is buried in the fourth paragraph. The ending (guide published two weeks before opening) is a good "what's next".

### statcan-population

**Після обмежень Оттави Канада втратила 65 тисяч тимчасових резидентів**

У третьому кварталі населення Канади збільшилося лише на 0,2 %. Для цього періоду це найповільніший приріст з 2020 року, повідомило Статистичне управління Канади (Statistics Canada).

Станом на 1 жовтня в країні жили 41,7 млн людей. Зростання майже повністю забезпечили ті, хто отримав постійне резидентство (PR). Натомість кількість непостійних резидентів, до яких належать іноземні студенти й тимчасові працівники, скоротилася на 65 тисяч.

Це сталося після того, як федеральний уряд протягом останніх двох років оголосив обмеження на видачу дозволів на навчання та зміни в програмах тимчасової праці. Оттава заявляла, що хоче зменшити частку тимчасових резидентів у населенні.

Серед провінцій найшвидше населення зросло в Альберті — на 0,5 %. В Онтаріо та Британській Колумбії приріст був меншим за 0,1 %.

Економісти зазначають: повільніше зростання послабить тиск на орендну плату у великих містах. Водночас воно може поглибити брак працівників у медицині та будівництві.

Judge: Accuracy: facts and numbers match. Small slips: "найповільніший приріст з 2020 року" slightly shifts the source's "slowest for that period since 2020"; the headline says Canada "lost 65 thousand temporary residents", but the source says the number fell by 65,000 (a net change, not people lost), and it presents the cause as "after restrictions" in a simplified way. Also "(PR)" is added to "постійне резидентство" in the body, which follows the glossary, but "ті, хто отримав постійне резидентство" is a slightly loose rendering of "new permanent residents".
Language: mostly natural. "Оттава" is used for the federal government, which is acceptable. "Поглибити брак працівників" is a bit awkward; "посилити нестачу працівників" would be better. "Непостійних резидентів" is fine.
Headline: it is a neutral, number-based summary and not the tension or stakes. It does not say why it matters, such as the trade-off of easing rents against worsening labour shortages. It is also 10 words, so the length is fine. "Оттави" is ambiguous.
Usefulness: it tells what happened, but there is no explanation of what this means for Ukrainians in Canada, such as temporary status holders (CUAET, study or work permits). The source does not support specific advice, so this gap is acceptable, but the post is a plain retelling.
Story: the lede is a procedural statement of the statistic, with no strongest hook. The key tension, rents versus labour shortages, is buried in the last paragraph. The ending is the economists' view, not what happens next. There is no quote. It is a correct retelling but not a strong newsroom piece.

### akwesasne-policing

**Поліція могавків і Провінційна поліція Онтаріо (OPP) патрулюватимуть річку разом**

Рада могавків Аквесасне (Mohawk Council of Akwesasne) і Провінційна поліція Онтаріо (OPP) підписали п'ятирічну угоду на 12 млн доларів. Про це в понеділок повідомили в раді.

Аквесасне — громада могавків на стику кордонів Онтаріо, Квебеку та штату Нью-Йорк. Поліцейська служба могавків Аквесасне (Akwesasne Mohawk Police Service) і OPP спільно патрулюватимуть річку та автотраси поблизу громади.

Гроші підуть також на новий поліцейський відділок на острові Корнволл (Cornwall Island) і на підготовку восьми нових поліцейських.

Верховна вождиня Лора Бенедикт (Laura Benedict) наголосила, що угода визнає поліцію могавків першою службою, яка реагує на події в громаді. «Наші поліцейські знають ці води й ці родини. Це дає їм ресурси, щоб виконувати свою роботу», — сказала вона.

В OPP уточнили, що спільні патрулі зосередяться на боротьбі з контрабандою, а влітку — ще й на безпеці на воді.

Judge: Accuracy: "Аквесасне — громада могавків на стику кордонів" is fine. "Автотраси" for highways is acceptable but slightly stilted. "Рада могавків Аквесасне" is okay, but "Mohawk Council" should be "Рада могавків Аквесасне" with the English name in brackets, which was done. "Верховна вождиня" for Grand Chief is acceptable. The post says the money pays for the station and training, which matches the source. Minor: "боротьбі з контрабандою" is a small expansion of "focus on smuggling". The source says "Mohawk police are the first responders", and "першою службою, яка реагує" is fine.
Language: mostly natural. "на стику кордонів" is a bit clumsy. "автотраси" is not the best word; "шосе" would be better. "спільно патрулюватимуть" is OK. "Гроші підуть також" is fine.
Headline: neutral procedural summary with no stakes or human angle. It lacks the key idea, such as the police being recognised as first responders or the money for a new station and officers. It runs 11 words, which is within the limit. It also does not say the deal is worth $12 million.
Story/usefulness: the lede repeats the headline and is a plain retelling. It does not lead with a number or what changes. It does not explain why this matters to Ukrainians in Canada, and that is acceptable if not honest to claim. The quote is placed after the details and the post ends on the OPP focus, with no look at what happens next. There is some repetition in the structure. It reads as a correct retelling and not a post an editor would run as is.

### quebec-museum

**Музей сучасного мистецтва Монреаля відкривається після реконструкції за 40 млн доларів**

Музей сучасного мистецтва Монреаля (Musée d'art contemporain de Montréal) у суботу знову прийме відвідувачів. Реконструкція будівлі в комплексі Place des Arts тривала чотири роки й коштувала 40 млн доларів.

Першою виставкою стане огляд творчості художниці Катерини Лисенко (Kateryna Lysenko). Вона народилася в Харкові, а з 1998 року живе в Монреалі. У музеї покажуть 60 її робіт. Серед них — серія великих полотен, які Лисенко створила після поїздки до рідного міста 2023 року.

«Я хотіла, щоб люди побачили Харків як місто світла, студентів і музики, а не лише як місце з новин», — сказала художниця на передпоказі в четвер.

Після реконструкції музей отримав ще 2000 квадратних метрів виставкових залів, новий вхід з боку вулиці Сент-Катрін (Sainte-Catherine) і безкоштовну громадську терасу. Щопершої неділі місяця вхід буде безкоштовним.

Виставка триватиме до 12 квітня.

Failed checks: facts: missing: 60 (робіт|творів)

Judge: Facts all match the source. Language: "Щопершої неділі місяця" is clumsy (better "Першої неділі кожного місяця"); "передпоказ" is acceptable but a bit stiff. Headline is a neutral summary of the renovation (cost and reopening) and leaves out the human angle that matters most to this audience: the opening show is by Kharkiv-born artist Kateryna Lysenko, who lives in Montreal. Lede leads with the building and its budget. The Ukrainian connection and the strong Lysenko quote come second, so the story is a correct retelling but not a newsroom-style piece. The practical details (free first Sundays, the terrace) come after the quote. The ending is only the end date of the exhibition, which is acceptable. The post does not say why the show matters to Ukrainians in Canada.

### cra-ccb-tips

**Канадська допомога на дітей (CCB) зупиниться в липні для родин без декларації**

Агенція доходів Канади (CRA) нагадує: щоб канадська допомога на дітей (CCB) надходила без перерв, податкову декларацію потрібно подати до 30 квітня. Це стосується й родин, які торік не мали доходу.

Розмір виплат щороку в липні перераховують за чистим доходом сім'ї за попередній рік. Якщо CRA не має декларації від обох батьків, виплати з липня припиняються, доки декларацію не подадуть і не опрацюють. Максимальна допомога на дитину до шести років нині становить 8157 доларів на рік.

Що можна зробити:
• Переконайтеся, що кожен із батьків подав власну декларацію до 30 квітня — навіть без доходу.
• Якщо ви нещодавно приїхали й ще не оформили допомогу, подайте заявку через CRA My Account після отримання номера соціального страхування (SIN).
• Заявку можна надіслати й поштою: заповніть форму RC66 разом із RC66SCH, де запитують про статус резидента та доходи поза Канадою.
• Якщо дохід невисокий, зверніться до громадської податкової клініки з волонтерами — декларацію там подають безкоштовно.

Judge: Facts match the source: April 30 deadline, no-income families, July recalculation, both parents' returns, RC66/RC66SCH, SIN, My Account, volunteer clinics, $8,157. Problems: (1) The headline says the benefit "зупиниться" as a certainty, but the source says it stops only if no return is filed. The headline is also a flat procedural summary. It leaves out the hook that even families with no income must file. (2) The full name "канадська допомога на дітей (CCB)" appears in the headline and again in the lede, so the glossary name is repeated and the lede is clumsy. (3) The $8,157 figure is not attributed to the CRA, and the post leaves out that the return is for 2026 as the source says. (4) The lede is a generic reminder with no person or concrete stake. The text ends on a list of tips with no "what's next" beat. The tip to file "до 30 квітня" repeats the lede. (5) Language is mostly natural. "Перераховують за чистим доходом" and "доки декларацію не подадуть і не опрацюють" are acceptable but slightly bureaucratic.

### health-canada-recall-tips

**Канадським батькам радять не годувати малюків сумішшю Maple Meadow через можливу бактерію**

Міністерство охорони здоров'я Канади (Health Canada) закликало батьків припинити використання трьох партій сухої дитячої суміші Maple Meadow. У продукті може бути бактерія Cronobacter. Відкликані банки по 800 грамів продавали в продуктових крамницях і аптеках по всій країні. Термін придатності в них спливає в червні 2027 року, а коди партій надруковані на дні банки.

Випадків захворювання поки не зафіксовано. Інфекція Cronobacter трапляється рідко, але для новонароджених вона може бути серйозною. Найбільше ризикують діти, які народилися передчасно, та малюки з ослабленим імунітетом. Симптоми — гарячка, поганий апетит, незвичний плач і сильна млявість.

Відкликану суміш не можна давати немовлятам. Її слід повернути в магазин, де купили, і отримати гроші назад. Якщо після такої суміші в дитини з'явилися симптоми, одразу телефонуйте лікареві або на номер 811.

Що можна зробити:
• Перегляньте вдома банки Maple Meadow по 800 грамів і відкладіть їх окремо, щоб ніхто не годував з них малюка.
• Не переливайте суміш в інший посуд: так ви втратите код партії, надрукований на денці банки.
• Не викидайте банку, поки не віднесете її в магазин, де купували, і не запитаєте про повернення грошей.
• Якщо дитина пила таку суміш і поводиться незвично, зателефонуйте лікарю або на номер 811 і назвіть марку суміші.

Judge: Accuracy: "Термін придатності ... спливає в червні 2027" is a slight shift from "best-before dates in June 2027" (best-before is not the same as expiry; best-before dates are in June 2027, not necessarily expiring in June). The headline says "Канадським батькам радять не годувати", which is softer than the source's "stop using / do not feed". The "Що можна зробити" list adds advice not in the source: "не переливайте суміш", "не викидайте банку", "назвіть марку суміші". This is sensible and safe, but it goes beyond the source. Language: mostly natural. "Поганий апетит" is a weak rendering of "poor feeding"; "телефонуйте лікареві" is slightly off. "Гроші назад" is colloquial. "Крамниця" is fine. "Відкликана" is fine.

Headline: it is informative but flat and procedural. It has 12 words, which is at the limit. It doesn't say that three lots are affected or that no illnesses have been reported. "Maple Meadow" is left bare, although "суміш" gives context. It has no stakes or human angle.

Story: it is a correct retelling, but the lede is the procedural recall announcement rather than a strong hook, such as what parents should check right now. The order is fine. It ends with a list of advice instead of what happens next. The key identifying detail (the lot codes) is mentioned, but the lot numbers are not given, and the post doesn't say where to find them beyond "на дні банки". Repetition: the 811 and refund advice appear both in the text and in the list, which is padding.

### region-quebec-story

**Апеляційний суд Квебеку підтвердив ліміт 2000 нових дозволів на дитсадки на рік**

Апеляційний суд Квебеку (Quebec Court of Appeal) залишив чинним правило, за яким провінція видає не більше 2000 нових дозволів на субсидовані дитячі садки на рік. Коаліція батьківських організацій намагалася його оскаржити, але програла.

Позивачі стверджували, що обмеження несправедливе до новоприбулих сімей: саме вони частіше стоять у списках очікування. Троє суддів одноголосно визнали, що провінція має право планувати розширення мережі.

За даними міністерства у справах сімей, у списку очікування зараз близько 33 тисяч дітей.

Адвокат коаліції Марк-Андре Трембле (Marc-André Tremblay) повідомив, що його клієнти розглядають можливість звернутися до Верховного суду Канади (Supreme Court of Canada). Подати апеляцію можна протягом 60 днів.

Failed checks: reviewer: Заголовок — нейтральний виклад процедури («підтвердив ліміт»). У ньому немає ключової думки: суд відхилив скаргу батьківських організацій, а в черзі близько 33 тисяч дітей. Читач не бачить, що це означає для сімей. Також пропущено, що йдеться про субсидовані садки.

Judge: Accuracy: the source says "3-0 decision"; "одноголосно" is a fair rendering. "Ministry" is rendered as "міністерство у справах сімей", which is acceptable. "Within 60 days" is slightly firmer than the source ("within the 60-day deadline"), and it isn't stated that the deadline applies to the Supreme Court appeal. This is a minor point. "Зараз" is not in the source.
Headline: a neutral procedural summary, and it doesn't carry the tension (33,000 children waiting, newcomer families, the coalition losing and considering a further appeal). At 12 words, it sits at the limit. "Дитсадки" is colloquial. It names no people and gives no stakes.
Language: mostly natural. "Позивачі" is slightly off, since the coalition was the challenger/appellant. "Дитсадки" in the headline is informal. The English names in brackets are acceptable. "Залишив чинним" is fine.
Story: the lede is the procedural ruling rather than the human stakes (33,000 children on the waiting list). The 33,000 figure is buried in the third paragraph. There is no explanation of why it matters to newcomer families in Canada. It does end on what comes next, but flatly. It is a correct retelling and not a strong newsroom piece.
Usefulness: it explains what happened but gives little on why it matters to Ukrainian newcomers. It would be more useful if it said that newcomer families are more likely to be on waiting lists, which the source does say, and framed that for the audience.

### whole-story

**Вінніпезька агенція скасовує вечірні курси англійської, які відвідують близько 300 українців**

Близько 300 українців, які приїхали до Канади за програмою CUAET, відвідують вечірні курси англійської у Вінніпезі. З 31 березня цих занять не буде.

Їх скасовує агенція Prairie Welcome Centre, яка допомагає новоприбулим. Через зміну в розподілі федеральних коштів на підтримку іммігрантів її грант цього року скоротили на 18%. Денні курси й семінари з пошуку роботи тривають.

Вечірні групи обирали переважно ті, хто працює вдень. «Це студенти, які мають по дві роботи й дітей удома. Саме їх ми й втратимо», — сказала виконавча директорка агенції Лена Гарт (Lena Hart).

Торік агенція допомогла приблизно 2400 новоприбулим. Близько 1100 із них приїхали з України за програмою CUAET.

Студенти можуть перейти на онлайн-курс, який проводить провінція. Він почнеться 7 квітня, а реєстрація відкриється 3 березня. Також можна записатися до списку очікування на денні заняття.

Judge: Facts, numbers and dates match the source, and the CUAET glossary term is used correctly. Headline: it is accurate but flat. It reports the cancellation and the number, but not the human stakes (working parents with two jobs losing access). It also doesn't say why the classes are ending (the 18% funding cut). Language: mostly natural. "Їх скасовує агенція" is slightly awkward because "їх" refers back to "занять" in the previous sentence. "Новоприбулим" is acceptable. Story: it opens with a number, which is good, but the lede centres on the 300 Ukrainians. The source doesn't say these are the only people affected, because the agency serves other newcomers too. The best quote is in the middle, and the post doesn't use it to lead. The ending, with options and dates, is useful. It leaves out that the evening classes also serve non-Ukrainian students, so the audience may overestimate how narrowly the cut is aimed at them.

### headline-key-idea

**«Мені не потрібні ваші $2000»: фермерка не підписала дозвіл для залізничників**

Власники ділянок у графстві Грей (Grey County) отримують нові листи від компанії Northline. Це федеральна компанія, яку створили, щоб спланувати й збудувати пасажирську залізницю Оуен-Саунд (Owen Sound) — Торонто. Вона просить дозволити її бригадам провести обстеження на землі й пропонує за доступ 2000 доларів. Польові дослідження потрібні, пояснюють у Northline, щоб обрати маршрут.

Stop the Northline Route — група мешканців, які виступають проти проєкту. Вони кажуть, що деяким власникам пропонували до 8000 доларів. Фермерка з околиць Маркдейла (Markdale) Рут Кімбол (Ruth Kimball) листа не підписала. «Мені не потрібні ваші 2000 доларів. Ця ферма в моїй родині вже 110 років», — сказала вона.

У компанії наголошують, що власники можуть відмовитися, а обстеження без письмового дозволу не проводитимуть. З питаннями можна телефонувати до земельного офісу компанії.

Що можна зробити:
• Перш ніж підписувати, уважно прочитайте умови: що саме ви дозволяєте, на який строк і хто відповідає за можливу шкоду на землі.
• Перед дзвінком до земельного офісу компанії Northline запишіть свої запитання, а під час розмови занотуйте дату й ім'я співрозмовника.
• Просіть, щоб усі домовленості були викладені письмово, і зберігайте копії листів та підписаних документів.
• Якщо вам важко з англійською, попросіть допомоги в того, хто добре знає мову, або проконсультуйтеся з юристом до підписання.

Failed checks: names_kept: wrong form: Northline, що, Це федеральна компанія

Judge: Headline: "залізничники" wrongly suggests railway workers, when the letters come from a federal planning company with survey crews. Northline is not named or described in the headline, which the editor's note requires. The quote is a good choice, but the headline doesn't make clear who is asking or what for.
Accuracy: the body is faithful. The line is "proposed" in the source, but the post drops that and says it is being built. The farmer "not signing" is fine.
Language: mostly natural. "земельний офіс" is a calque of "land office". "її бригадам" is slightly clumsy. Dollar format is inconsistent ($2000 / 2000 доларів).
Usefulness: it doesn't say why this matters to Ukrainians in Canada. The "what to do" list is generic and partly padded (note the call, keep copies). It is safe and has no invented specifics.
Story: the lede is a flat statement about letters and not the human reaction. The quote sits in the middle. The ending is about calling the office, not about what happens next, and the post doesn't say who else has refused or what the route timeline is (the source gives none).

