# Evaluation results

2026-12-14 · model `claude-sonnet-5-5` · prompts `1b3a1a68` · 12/12 posts written · 1/1 bad sources held back · **2/13 passed every check** · 150 Claude calls · $2.24 ($0.186 per post)

| Check | Pass rate |
| --- | --- |
| facts | 92% |
| glossary | 100% |
| people | 100% |
| names_kept | 100% |
| language | 100% |
| form | 92% |
| reviewer | 100% |
| grounded | 100% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 4.17 |
| language | 4.00 |
| usefulness | 3.67 |
| headline | 3.25 |
| story | 3.17 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ucc-mentorship | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| ircc-cuaet-pr | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| quebec-museum | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 3/4/4 |
| cra-ccb-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| guard-wrong-source | ✅ guard: held back | | | | | | | | |
| region-quebec-story | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| headline-key-idea | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | 5/4/4 |

## Details

### min-wage-mb

**Манітоба з 1 жовтня підвищить мінімальну зарплату до 16,50 долара через інфляцію**

Мінімальна оплата праці в Манітобі з 1 жовтня зросте на 65 центів і становитиме 16,50 долара за годину. Про це уряд провінції оголосив у вівторок.

Підвищення прив'язане до рівня інфляції в провінції — цього вимагає закон, ухвалений 2023 року.

За словами міністра праці Манітоби Деніела Моро (Daniel Moreau), мінімальну зарплату отримують близько 40 тисяч працівників, здебільшого в роздрібній торгівлі та сфері харчування. «Сім'ї й досі відчувають, скільки коштують продукти та оренда житла, а це коригування утримує зарплати на одному рівні з цінами», — сказав Моро на прес-конференції у Вінніпезі.

Торгова палата Манітоби (Manitoba Chambers of Commerce) зазначила, що малий бізнес візьме додаткові витрати на себе. Водночас організація попросила владу в наступні роки повідомляти роботодавців про зміни заздалегідь. За її словами, багато членів палати вже платять більше за мінімальну ставку, щоб залучити працівників.

З 1 жовтня роботодавці мають оновити оплату за всі відпрацьовані години, зокрема для студентів і працівників на неповну ставку. Мінімальна зарплата в Манітобі залишиться нижчою, ніж у Британській Колумбії, але вищою, ніж у Саскачевані.

Judge: Facts match the source (16.50, +65 cents, Oct. 1, 2023 law, about 40,000 workers, quote, Chambers of Commerce, comparison with BC and Saskatchewan). Language: "платять більше за мінімальну ставку" is a calque and should be "вище мінімальної ставки"; "на неповну ставку" is a bit awkward for part-time staff. Headline: plain and within 12 words, but "через інфляцію" slightly simplifies a legal indexation requirement. It is a procedural summary and does not point to the human stake, such as the 40,000 workers. Story: it is a faithful retelling in source order, with the lede on the rate and date. It never says what this means for readers, for example workers or employers among newcomers. It ends on a provincial comparison instead of what happens next, such as the Oct. 1 start or the chamber's request for more notice. The chamber's request is placed mid-story and not used as the closing point.

### rcmp-deepfake

**Мешканці Метро-Ванкувера втратили 2,3 млн доларів через романтичні шахрайства з дипфейк-відео**

Канадська королівська кінна поліція (RCMP) попереджає про романтичні шахрайства, у яких зловмисники видають себе за реальних людей за допомогою відео, створеного штучним інтелектом. Від початку року 85 мешканців Метро-Ванкувера втратили через такі афери загалом 2,3 млн доларів.

Здебільшого схема однакова. Шахрай знайомиться з жертвою в застосунку для знайомств або в соцмережах. Далі він проводить короткі відеодзвінки, під час яких дипфейк підміняє обличчя та голос, і вигадана особа здається цілком реальною.

«Дзвінки виглядають справжніми, і саме тому такі шахрайства дуже ефективні», — зазначила сержантка Прія Сандху (Priya Sandhu) з підрозділу фінансових злочинів RCMP у Саррі (Surrey). За її словами, коли довіра вже є, з'являється прохання про гроші. Приводи бувають різні: медична невідкладна ситуація, заблокований банківський рахунок або вигідна інвестиційна пропозиція.

Поліція називає ознаки, на які варто зважати:

▪️ партнер не може зустрітися наживо;
▪️ під час дзвінка людина раптово завершує розмову, коли її просять повернути голову;
▪️ вас просять надіслати криптовалюту або подарункові картки.

Якщо ви вже переказали гроші, негайно зв'яжіться з банком. Також повідомте місцеву поліцію та Канадський антишахрайський центр (Canadian Anti-Fraud Centre).

Judge: Accuracy: the headline and lede say residents "lost" 2.3M "through" deepfake scams. The source says 85 people reported losing it, so it's reported losses and the headline states it as established fact. The source says "in most cases", which the body renders correctly as "здебільшого". "Від початку року" matches "so far this year". The advice to report to the Canadian Anti-Fraud Centre is in the source; nothing is invented.

Language: mostly natural. "Зловмисники" is fine. "Афери" is OK. "Медична невідкладна ситуація" is slightly awkward; "термінна медична ситуація" or "невідкладне лікування" would read better. "Зважати на ознаки" is acceptable. "Приводи бувають різні" is slightly colloquial. The glossary name is used correctly, in the sentence.

Headline: it is a plain summary of the numbers and does not state the tension or human hook that the editors want. It is a long 13 words (over the 12 limit). Count: Мешканці(1) Метро-Ванкувера(2) втратили(3) 2,3(4) млн(5) доларів(6) через(7) романтичні(8) шахрайства(9) з(10) дипфейк-відео(11), so it is 11 words, within the limit. It is still neutral and lacks the angle the editors ask for, e.g. that the calls look real.

Story: the lede is solid, with a number up front. The post does not say why it matters to Ukrainian readers in Canada, which is acceptable. The quote is placed well. The ending is a to-do list rather than what police or investigators do next, which is acceptable here. The "Що можна зробити" content is correct and safe. It is a competent retelling but not a standout.

### ucc-mentorship

**Конгрес українців Канади запустив в Едмонтоні програму наставництва для новоприбулих українців**

Провінційна рада Альберти Конгресу українців Канади (Ukrainian Canadian Congress, КУК) запустила в Едмонтоні програму наставництва для українців, які приїхали до Канади за програмою CUAET. У ній беруть участь 120 волонтерів. Здебільшого це українці Канади, що працюють у кваліфікованих робітничих професіях, медицині та інженерії.

Кожен наставник зустрічатиметься зі своїм підопічним щонайменше двічі на місяць упродовж пів року. Він допомагатиме шукати роботу, підтверджувати кваліфікацію, орендувати житло та заповнювати урядові форми.

«Багато хто приїхав із міцними професійними навичками, але не знає, як тут усе влаштовано, а пояснити нікому. Наставник заощаджує місяці спроб і помилок», — каже координаторка програми Галина Мороз (Halyna Moroz).

Програму фінансує Prairie Bridges Foundation — приватний фонд із Калгарі. Він зобов'язався виділити 250 тисяч доларів протягом двох років.

Заявки приймають до 15 січня — і від новоприбулих, які хочуть мати наставника, і від тих, хто готовий стати волонтером. Наступного року рада планує поширити програму на Калгарі, якщо дозволить фінансування.

Judge: Facts match the source (120 mentors, twice a month for six months, $250,000 over two years, Jan 15 deadline, Calgary expansion).
Language: "урядові форми" is a calque (better "урядові анкети/документи"). "кваліфікованих робітничих професіях" is a slightly awkward rendering of "trades". The English name in brackets inside the KUK mention is unnecessary.
Headline: a neutral procedural summary. It does not say what is at stake (skilled newcomers who don't know how things work here, a mentor for each). CUAET is not described. Technically it is under 12 words and has no private name.
Story: the lede is institutional ("the council launched a program") rather than a concrete hook about the newcomers' problem or the numbers. The strongest quote comes only in the third paragraph. The funding and deadline are fine, and the ending on next steps (Calgary) is good. It is a correct retelling but not publish-as-is. The post does not say how to apply.

### ircc-cuaet-pr

**Українцям з CUAET відкриють шлях до резидентства, але ліміт заяв критикують**

Українці, які приїхали до Канади за програмою CUAET, зможуть з 2 березня подати заяву на постійне резидентство (PR). Міністерство імміграції, біженців і громадянства Канади (IRCC) прийме до 10 000 заяв, повідомило відомство в четвер.

Конгрес українців Канади (КУК) привітав рішення, але назвав ліміт замалим. За програмою CUAET з 2022 року приїхало понад 300 000 українців, а десятки тисяч із них, за словами КУК, досі мають тимчасовий статус.

Вимоги такі. Потрібен щонайменше рік досвіду роботи на повну ставку в Канаді, набутого після приїзду за CUAET. Також потрібен результат мовного тесту не нижчий за CLB 5 з англійської або NCLC 5 з французької.

До заяви можна включити членів родини, які перебувають у Канаді. Той, хто подається поза Квебеком, має також планувати жити поза Квебеком: ця провінція проводить власний відбір.

Посібник для подання заяви та перелік необхідних документів міністерство опублікує за два тижні до відкриття шляху.

Judge: Accuracy: facts match the source. Minor issue: "відкриють шлях... зможуть з 2 березня подати" is fine, but "прийме до 10 000 заяв" is fine too. "Ліміт замалим" slightly compresses the source, where the group says the cap is too low. The headline does not describe CUAET, which is an unfamiliar program name; the glossary form "програма CUAET" is not used in the headline. Headline is 10 words, has a verb and a clear subject, and carries the tension (cap criticized) as the editor wants, but "критикують" is a bit loose, since only the КУК criticizes. Language: mostly natural. "Шлях" for pathway is a slight calque, and "Той, хто подається поза Квебеком" is clumsy. "Вимоги такі." is choppy. The lede is a procedural summary rather than a strong one with a number or a person. The КУК quote or reaction is placed before the requirements, which breaks the order, and the post has no direct quote. The ending (guide publication) is a proper "what's next". Missing: the guide is published two weeks before opening, so no exact date is stated, which is correct. Glossary: PR is given, and the IRCC full name is given. "Програма CUAET" is used in the body, but the first mention is "з CUAET" in the headline and "за програмою CUAET" in the lede, which is fine. "Міністерство імміграції Канади" is not used as the short form after the first mention; "міністерство" is used instead, which is acceptable.

### statcan-population

**Населення Канади зросло лише на 0,2 % через скорочення тимчасових резидентів**

Населення Канади в третьому кварталі зросло лише на 0,2 % — це найповільніший приріст для цього періоду з 2020 року. Про це в середу повідомило Статистичне управління Канади (Statistics Canada). За оцінкою агентства, станом на 1 жовтня в країні проживало 41,7 млн людей.

Приріст майже повністю забезпечили ті, хто отримав постійне резидентство (PR). Кількість непостійних резидентів, до яких належать іноземні студенти й тимчасові працівники, скоротилася на 65 тисяч.

Спад настав після обмежень на видачу дозволів на навчання та змін у програмах тимчасової праці, які федеральний уряд оголосив протягом останніх двох років. В Оттаві заявили, що хочуть зменшити частку тимчасових резидентів у населенні.

Економісти зазначають, що повільніше зростання населення послабить тиск на ринок оренди у великих містах. Водночас воно може поглибити нестачу працівників в охороні здоров'я та будівництві.

Серед провінцій найшвидше зростала Альберта — на 0,5 %. В Онтаріо та Британській Колумбії приріст був меншим за 0,1 %.

Judge: Accuracy: facts and numbers match the source. Minor slip: "Приріст майже повністю забезпечили ті, хто отримав постійне резидентство" is a slight rewording of "new permanent residents" (newly arriving), which risks implying people already in Canada who got status. "Ottawa" rendered as "В Оттаві заявили" instead of the federal government, a small imprecision. "Спад настав після" implies a causal and temporal link and is slightly stronger than the source's "follows".
Language: mostly natural. "Спад настав" is a bit stilted. "тисяч" is fine. "забезпечили" is acceptable. "послабить тиск" is a mild calque. The glossary form of Statistics Canada is correct. PR is introduced for the permanent residence, but the glossary asks for "постійне резидентство (PR)" and it is used correctly, though it is not woven into the sentence smoothly.
Usefulness: it is a plain retelling with no explanation of what this means for Ukrainians in Canada, such as newcomers, students, workers or those applying for PR. It has no human angle and no what's next. The audience link is missing.
Headline: clear, with a subject and a verb, under 12 words. But it is a neutral summary and does not carry the tension the editorial notes ask for, such as the fall in temporary residents, the lowest growth since 2020 or the effect on rents and labour. The cause phrasing "через скорочення" is slightly loose, since growth came from PR while temporary residents fell.
Story: the lede is a number and is fine, but the order follows the source one-to-one. There is no quote and no look ahead. It ends on a provincial detail, which is the weakest ending. It is a correct retelling, not a crafted story.

### akwesasne-policing

**Поліція могавків отримає 12 млн доларів і спільні патрулі з поліцією Онтаріо**

Рада могавків Аквесасне (Mohawk Council of Akwesasne) і Провінційна поліція Онтаріо (OPP) підписали п'ятирічну угоду про поліцейське обслуговування вартістю 12 млн доларів. Про це в понеділок повідомила рада.

Поліцейська служба могавків Аквесасне (Akwesasne Mohawk Police Service) і OPP спільно патрулюватимуть річку та шосе поблизу громади. Вона розташована на стику кордонів Онтаріо, Квебеку та штату Нью-Йорк.

Гроші спрямують на нову поліцейську дільницю на острові Корнуолл (Cornwall Island) і на навчання восьми нових поліцейських.

Головна вождиня Лора Бенедикт (Laura Benedict) наголосила, що угода визнає поліцію могавків першою службою реагування в громаді.

«Наші поліцейські знають ці води й ці родини. Це дає їм ресурси, щоб виконувати свою роботу», — сказала вона.

У OPP повідомили, що спільні патрулі зосередяться на боротьбі з контрабандою та на безпеці на воді в літні місяці.

Judge: Accuracy: "Rada могавків Аквесасне" is fine, but the headline says "отримає 12 млн" for the Mohawk police, while the source says the money also pays for a station and training, and the deal is between the council and OPP, so this is a slight distortion. The post also never says that the money pays for the station and training "under the deal" in a clear way, and "на стику кордонів" is a loose rendering of "straddles". Language: mostly natural. "Поліцейське обслуговування" is a bit bureaucratic, "службою реагування" is a calque of "first responders" (better "першими, хто реагує на виклики"), and "Головна вождиня" for Grand Chief is acceptable. "Могавків" is in the glossary form. The first mention of OPP is correct (Провінційна поліція Онтаріо (OPP)). Headline: it is neutral and procedural, with no stake or human angle, as the editor's note requires. It is also long (13 words by count), uses "поліції Онтаріо" instead of the glossary name, and does not say "п'ятирічна угода". Story: the lede is a procedural retelling of the source. The quote is placed mid-story, and the post doesn't say why it matters to Ukrainians in Canada (and should not force it). The ending is the OPP focus, not what's next. It is a correct retelling but not a strong newsroom piece.

### quebec-museum

**Музей сучасного мистецтва в Монреалі відкрився після реконструкції виставкою про Харків**

Музей сучасного мистецтва Монреаля (Musée d'art contemporain de Montréal) відчиняє двері для відвідувачів у суботу. Першою його виставкою стає огляд робіт монреальської художниці Катерини Лисенко (Kateryna Lysenko), яка народилася в Харкові. У Монреалі вона живе з 1998 року.

Серед 60 робіт експозиції — серія великих полотен, написаних після поїздки до рідного міста 2023 року. На передпоказі в четвер художниця сказала:

«Я хотіла, щоб люди бачили Харків як місто світла, студентів і музики, а не лише як місце з новин».

Будівлю в комплексі Place des Arts реконструювали чотири роки. Ремонт коштував 40 млн доларів. Музей розширили: тепер у ньому на 2000 квадратних метрів більше виставкових залів. З'явилися новий вхід з боку вулиці Сент-Катрін (Sainte-Catherine) і безкоштовна громадська тераса.

Вхід до музею безкоштовний першої неділі кожного місяця. Виставку Лисенко можна побачити до 12 квітня.

Judge: Accuracy: the headline says the museum "відкрився" (past tense), but the source says it reopens on Saturday, so the tense is wrong. The body says "монреальська художниця", which is a small embellishment; the source says she was born in Kharkiv and lives in Montreal. "Ремонт коштував 40 млн доларів" is fine. The source says "$40-million" without a currency, and "доларів" is a reasonable reading but is not confirmed.
Language: mostly natural. "відчиняє двері" is fine. "Першою його виставкою стає огляд" is slightly stiff. "Сент-Катрін" is acceptable.
Headline: it is neutral and has no private name, but "відкрився" is the wrong tense. It also doesn't say the museum is closed after four years of renovation and $40 million. It misses the human angle the editor wants: the Kharkiv-born artist's wish to show the city as more than news. The headline has 11 words.
Story: the lede is a plain retelling that starts with the opening. It doesn't lead with the strongest angle for Ukrainians in Canada, a Kharkiv-born artist's show. The quote is placed well. The ending is a bare list of practical details, with no wider context.

### cra-ccb-tips

**Родини без декларації з липня не отримають канадську допомогу на дітей (CCB)**

Агенція доходів Канади (CRA) нагадує: щоб канадська допомога на дітей (CCB) надходила без перерв, родини мають подати податкову декларацію 2026 року до 30 квітня. Вимога стосується й тих, хто торік не мав доходу. Розмір допомоги щороку в липні перераховують за чистим доходом родини за попередній рік. Якщо в CRA немає декларації обох батьків, виплати припиняють у липні й відновлюють після того, як декларацію подадуть і опрацюють.

Максимальна допомога на дитину до шести років нині становить 8157 доларів на рік. Новоприбулі, які ще не оформили CCB, можуть подати заявку через CRA My Account після отримання номера соціального страхування (SIN). Інший спосіб — надіслати поштою форми RC66 і RC66SCH, де запитують про статус резидента та доходи за межами Канади. Родини з невисоким доходом можуть безкоштовно подати декларацію через волонтерські податкові клініки в громадах.

Що можна зробити:
• Нагадайте другому з батьків подати власну декларацію до 30 квітня, навіть якщо в нього не було доходу.
• Якщо заявки на CCB ще немає, спершу отримайте SIN: після цього її можна подати через CRA My Account.
• Для заявки поштою заповніть форми RC66 і RC66SCH і заздалегідь зберіть дані про статус резидента та доходи за межами Канади.
• Якщо дохід невисокий, знайдіть волонтерську податкову клініку у своїй громаді й подайте декларацію там.

Judge: Facts, figures, form names and glossary terms match the source. Minor problems:
- The headline says families "without a return" lose the benefit. The source says payments stop when the CRA has no return for both parents, so the headline slightly overgeneralizes. "Не отримають" is also stated more flatly than the source's conditional.
- The lede is a bland "CRA reminds" opening, not the consequence in the headline. The body gives the 2026 return, the April 30 deadline and the no-income rule before the July stoppage.
- The "Що можна зробити" list largely repeats the body (SIN, RC66, clinics), which is padding. The tip to get a SIN first is a mild inference. The source does not say the mail route needs a SIN.
- The post ends on a list of actions, not on what happens next, such as the July recalculation.
- Language is mostly natural. "Перераховують" and "нині" are fine. "Подати заявку... яку подати" style repetition in the list is slightly clumsy.

### health-canada-recall-tips

**Міністерство охорони здоров'я Канади (Health Canada) застерегло від немовлячої суміші Maple Meadow**

Міністерство охорони здоров'я Канади (Health Canada) закликає батьків припинити використання трьох партій сухої дитячої суміші Maple Meadow. Вона може бути забруднена бактерією Cronobacter.

Йдеться про банки по 800 грамів, які найкраще вжити до червня 2027 року. Їх продавали в продуктових магазинах і аптеках по всій країні. Номери партій надруковані на денці кожної банки. Про випадки захворювання поки не повідомляли.

Інфекції, спричинені Cronobacter, трапляються рідко, але для новонароджених можуть бути серйозними. Найбільше ризикують недоношені діти й малюки з ослабленим імунітетом. Симптоми: гарячка, поганий апетит, незвичний плач і сильна млявість.

Відомство радить не годувати дітей забракованою сумішшю та повернути її в магазин, де її купили, щоб отримати гроші назад. Якщо після такої суміші в дитини з'явилися симптоми, одразу зверніться до лікаря або за номером 811.

Що можна зробити:
• Переверніть банку Maple Meadow і звірте номер партії на денці з повідомленням міністерства. Якщо не певні, суміш не давайте.
• Відставте відкликану банку окремо від іншої суміші, щоб її випадково не використали.
• Якщо вдома не лишилося безпечної суміші, запитайте в лікаря або фармацевта, чим годувати дитину.
• Якщо дитина вже пила суміш із відкликаної партії, стежте за її станом. За перших симптомів телефонуйте лікарю або на 811.

Judge: Headline: "застерегло від немовлячої суміші" is vague and not a plain news statement. It omits the key facts: a recall, three lots, Cronobacter. It also uses "немовлячої", while the body says "дитячої". The source says "recalls", so "відкликало" would be clearer. Lede: it opens with the agency and a procedural call to stop use. It doesn't lead with what readers need most, which is to check the lot codes on the can, the June 2027 date and the fact that no illnesses are reported. Accuracy: "забракованою сумішшю" is a slight shift. The source says "may be contaminated", not that the formula is defective. "Відомство радить" softens "should not feed". The 811 number is in the source. The action list adds general advice: ask a doctor or pharmacist what to feed the baby, and keep the can separate. This is reasonable and safe, but "Якщо не певні, суміш не давайте" is an unsourced extension. The lot codes themselves are not given, and the post doesn't say where to find the recall notice ("з повідомленням міністерства" implies one is available). Language: "гроші назад" is a bit colloquial, and "Відставте" is slightly awkward. The ending is an advice list, not a "what's next".

### region-quebec-story

**Суд Квебеку залишив ліміт на дозволи для субсидованих дитсадків; батьки зважують апеляцію**

Апеляційний суд Квебеку (Quebec Court of Appeal) став на бік провінції й залишив чинним ліміт у 2000 нових дозволів на субсидовані дитячі садки на рік. Батьківські організації, які вважають, що через це програють насамперед новоприбулі сім'ї, розглядають можливість оскарження, а в черзі на місце, за даними міністерства у справах сімей, стоять близько 33 тисяч дітей.

Рішення ухвалили трьома голосами проти нуля. Його оголосили в четвер.

Правило оскаржила коаліція батьківських організацій. Вона стверджувала, що ліміт несправедливий щодо новоприбулих сімей, які частіше опиняються у списках очікування.

Суд із цим не погодився. На його думку, провінція має право планувати розвиток мережі дитячих садків.

Коаліція може звернутися до Верховного суду Канади (Supreme Court of Canada). На це в неї є 60 днів. Адвокат коаліції Марк-Андре Трамбле (Marc-André Tremblay) повідомив, що його клієнти розглядають таку можливість.

Failed checks: facts: missing: 3[-–—:]0|одноголосно|трьох суддів|троє суддів|усі троє

Judge: Accuracy: mostly faithful. Minor slips: "батьківські організації ... розглядають можливість оскарження" is attributed to the coalition via the lawyer, which is fine. The lede says the groups believe newcomers "lose most of all", which slightly overstates the source (it says newcomers are more likely to be on waiting lists). "Вона стверджувала" is fine. The post does not say that the appeal would go to the Supreme Court in the lede, only later. The source gives no date for the "Thursday" announcement, but the post reproduces it as is.
Language: natural overall. "стоять в черзі на місце" is slightly clumsy. "Квебеку" in the headline is fine, but "дитсадків" is colloquial. "У справах сімей" is a little odd for the Families Ministry (better "міністерство у справах сімей" or "Міністерство сім'ї"). "Правило оскаржила" is acceptable.
Usefulness: tells what happened but has no explanation of why it matters to Ukrainian newcomers in Quebec. The lede crams three ideas into one long sentence. It adds no practical context, e.g. what the cap means for waiting lists.
Headline: has a clear subject and verb, but it is 14 words, over the 12-word limit. It also joins two ideas with a semicolon. It is procedural rather than carrying the tension (newcomer families, 33,000 children waiting) as the editors' notes require. It does not name a private person, which is good.
Story: the lede is overloaded and mixes the ruling, the appeal and the waiting list in one sentence. The order is clear and it ends with what's next (the appeal), which is good. It has no direct quote. The 60-day deadline is correctly included. It is a correct retelling but not strong enough to run unchanged.

### whole-story

**Через скорочення гранту у Вінніпезі закриють вечірні курси англійської для працюючих новоприбулих**

Агенція Prairie Welcome Centre у Вінніпезі закриє вечірні курси англійської 31 березня. Причина — зміна в розподілі федеральних коштів на підтримку новоприбулих: грант агенції цього року скоротили на 18 %. Денні курси та семінари з пошуку роботи тривають.

Вечірні заняття відвідували переважно люди, які вдень працюють. Виконавча директорка агенції Лена Гарт (Lena Hart) каже:

«Це студенти, які мають по дві роботи й дітей удома. Саме їх ми й утратимо».

Торік агенція допомогла приблизно 2400 новоприбулим. Близько 1100 із них приїхали з України за програмою CUAET, а приблизно 300 із цієї групи ходять на вечірні курси.

Студенти можуть перейти на онлайн-клас, який проводить провінція. Реєстрація на нього відкриється 3 березня, а заняття почнуться 7 квітня. Ще один варіант — попроситися в список очікування на денні курси.

Judge: Accuracy: facts, numbers and dates match. Minor: "агенція допомогла" is a slight reframing of "served"; "семінари з пошуку роботи" is acceptable for job workshops; "провінція" is vague but follows the source. The glossary term CUAET is used as "програмою CUAET" without the full name, which is acceptable per the glossary.
Language: mostly natural. "Тривають" for "will continue" is slightly off in tense. "Попроситися в список очікування" is a bit awkward; "записатися до списку очікування" is better. "Новоприбулі" is fine.
Headline: 17 words, over the 12-word limit. It is also a procedural summary rather than the human tension the editorial notes ask for (e.g. people with two jobs losing access). It has no private name, which is good. "Для працюючих новоприбулих" is clunky.
Story: the lede is the cut itself and is a reasonable what-changes opener. The Ukrainian angle (about 300 CUAET arrivals in evening classes) is buried at the end of the post rather than leading. The quote is well placed. The ending covers the options and dates, which is what comes next. The post doesn't say that the "online class" is run by the province for people unable to attend daytime classes, but that is not in the source either. The "Що можна зробити" section is absent, which is fine.

### headline-key-idea

**Фермерка з графства Грей не підписала дозвіл для залізничної компанії Northline попри 2000 доларів**

«Мені не потрібні ваші 2000 доларів. Ця ферма в нашій родині вже 110 років», — каже Рут Кімболл (Ruth Kimball), яка господарює поблизу Маркдейла (Markdale) в графстві Грей (Grey County). Новий запит компанії Northline на доступ до своєї землі вона не підписала.

Northline — федеральна компанія, яку створили, щоб спланувати й збудувати пасажирську залізницю між Оуен-Саундом (Owen Sound) і Торонто. Власники землі в графстві отримують листи з проханням пустити на ділянки геодезичні бригади. За доступ компанія пропонує 2000 доларів і пояснює, що польові дослідження потрібні, аби обрати маршрут.

Група мешканців Stop the Northline Route, яка виступає проти проєкту, стверджує, що деяким власникам пропонували до 8000 доларів. Northline наголошує: власники можуть відмовитися, а без письмової згоди обстежень не буде. З питаннями можна звернутися до земельного офісу компанії.

Що можна зробити:
• Не поспішайте з відповіддю: візьміть час, щоб обміркувати пропозицію компанії Northline.
• Перед підписом запишіть свої запитання й передайте їх до земельного офісу компанії, зокрема про те, які ділянки й коли обстежуватимуть.
• Уважно прочитайте умови доступу до ділянки. За потреби проконсультуйтеся з юристом, який знається на нерухомості.
• Зберігайте всі листи від компанії та письмово фіксуйте будь-які домовленості.

Failed checks: form: title too long

Judge: Headline: 14 words, over the 12-word limit. It names no private person, which is correct, but it is clumsy: "не підписала дозвіл ... попри 2000 доларів" is stiff, and Northline is only called "залізнична компанія", without saying it is the federal company building the Owen Sound–Toronto passenger line. Body facts match the source (110 years, $2,000, up to $8,000, written permission, land office). Language is mostly natural, but a few phrases are bureaucratic ("наголошує", "дозвіл для компанії"). The lede is a strong quote and the order is clear. The ending is only a contact line, not what happens next. The advice list is generic and partly padding ("Не поспішайте... візьміть час"), and it adds nothing the source supports beyond common-sense tips. They are safe, but "зберігайте всі листи" and the lawyer tip are not tied to the story. No invented numbers or phone numbers.

