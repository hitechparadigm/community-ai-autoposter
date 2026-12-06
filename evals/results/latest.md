# Evaluation results

2026-12-06 · model `claude-sonnet-5-5` · prompts `4ba2a62b` · 11/11 posts written · 1/1 bad sources held back · **3/12 passed every check** · 79 Claude calls · $0.96 ($0.088 per post)

| Check | Pass rate |
| --- | --- |
| facts | 100% |
| glossary | 100% |
| people | 100% |
| names_kept | 100% |
| language | 100% |
| form | 91% |
| reviewer | 100% |
| grounded | 100% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 4.18 |
| language | 4.00 |
| usefulness | 3.36 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| ucc-mentorship | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| ircc-cuaet-pr | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | 5/4/4 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| quebec-museum | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| cra-ccb-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 3/4/4 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| guard-wrong-source | ✅ guard: held back | | | | | | | | |
| region-quebec-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |

## Details

### min-wage-mb

**З 1 жовтня мінімальна зарплата в Манітобі зросте до 16,50 долара**

Уряд Манітоби підвищить мінімальну погодинну оплату праці на 65 центів — до 16,50 долара. Про це провінційна влада оголосила у вівторок.

Підвищення прив'язане до рівня інфляції в провінції: так вимагає закон, ухвалений у 2023 році. За словами міністра праці Манітоби Деніела Моро (Daniel Moreau), мінімальну зарплату отримують близько 40 000 працівників, здебільшого в роздрібній торгівлі та закладах харчування. «Родини й досі відчувають вартість продуктів і житла, і ця зміна зберігає відповідність зарплат цінам», — сказав він на пресконференції у Вінніпезі.

Роботодавці мають перерахувати оплату за всі відпрацьовані години від 1 жовтня, зокрема для студентів і співробітників, які працюють неповний робочий день.

Торгово-промислова палата Манітоби (Manitoba Chambers of Commerce) заявила, що малий бізнес упорається зі змінами. Водночас організація просить владу в наступні роки повідомляти роботодавців про підвищення раніше. За її словами, багато членів палати й так платять більше за мінімальну ставку, щоб залучити працівників.

Ставка в Манітобі залишиться нижчою, ніж у Британській Колумбії, але вищою, ніж у Саскачевані.

Judge: Accuracy: "small business will cope/упорається" distorts the source, which says small businesses "would absorb the change"; this is close but slightly shifts the meaning. "Платять більше за мінімальну ставку" is a minor wording issue; it should be "вище мінімальної ставки". Language: "ця зміна зберігає відповідність зарплат цінам" is clumsy, and "вартість продуктів і житла" is a calque; "відчувають вартість" is unnatural. "повідомляти роботодавців" should be "завчасніше повідомляти роботодавцям". "Торгово-промислова палата Манітоби" is a loose rendering of the Chambers of Commerce. "Про це провінційна влада оголосила" is slightly stiff. Usefulness: the headline is a neutral procedural summary, which goes against the editorial note about tension, stakes or human reaction. It is also not framed around people. The post gives no explicit "why it matters" for Ukrainians in Canada, such as who is affected. The final sentence about BC and Saskatchewan is vague and has no figures. Dating "у вівторок" is fine.

### rcmp-deepfake

**Шахраї з дипфейк-відео виманили 2,3 млн доларів у мешканців Метро-Ванкувера**

Канадська королівська кінна поліція (RCMP) попередила мешканців регіону Метро-Ванкувер про романтичні шахрайства, у яких аферисти видають себе за інших людей за допомогою відео, створеного штучним інтелектом.

Від початку року 85 людей у регіоні заявили про втрати на загальну суму 2,3 млн доларів. Здебільшого шахраї знайомилися з жертвами в застосунках для знайомств або в соцмережах. Потім проводили короткі відеодзвінки, під час яких дипфейк підміняв обличчя й голос. Коли довіра з'являлася, лунало прохання про гроші: нібито на лікування, через заблокований рахунок або для інвестиції.

«Дзвінки виглядають справжніми, і саме тому ці схеми такі ефективні», — наголосила сержантка Прія Сандху (Priya Sandhu) з відділу фінансових злочинів RCMP у Серрі (Surrey).

Поліція називає ознаки обману. Співрозмовник не може зустрітися наживо. Дзвінок раптово уривається, коли його просять повернути голову. Просять переказати криптовалюту або купити подарункові картки. Хто вже надіслав гроші, має негайно звернутися до банку, а також повідомити місцеву поліцію і Канадський центр боротьби з шахрайством (Canadian Anti-Fraud Centre).

Judge: Accuracy: "Шахраї ... виманили 2,3 млн" states as fact that scammers extracted the money; the source says 85 people reported losing it (reported losses), so this is slightly overstated in the headline. "Нібито на лікування" slightly narrows "medical emergency" (терміновий медичний випадок). "Для інвестиції" is a loose rendering of "investment opportunity". Language: mostly natural. "Дипфейк підміняв обличчя й голос" is a bit awkward. "Інвестиції" would be better than "інвестиції" in the singular. "Коли довіра з'являлася" is slightly clumsy. The warning signs are written as three choppy fragments ("Співрозмовник не може... Просять переказати..."), and they lack a clear lead-in. "Заявили про втрати" is OK. Usefulness: There is no "what to do" section or clear reader takeaway beyond the final sentence. The headline is concrete, but it is a summary of numbers rather than a human-centred hook, and at 11 words it fits the limit. The text doesn't say why it matters to Ukrainians in Canada, for example that people often meet scammers on apps. The warning signs are not set out as an easy-to-scan list. The Canadian Anti-Fraud Centre is correctly named in English but has no Ukrainian gloss, and the post doesn't mention that the RCMP is the federal police. It doesn't say it is an "RCMP warning" until the lede, which is fine.

### ucc-mentorship

**Не втрачати місяці на пошуки: в Едмонтоні 120 наставників допомагатимуть українцям**

Провінційна рада Конгресу українців Канади (КУК) в Альберті запустила в Едмонтоні програму менторства для українців, які приїхали до Канади за програмою CUAET.

Наставниками стали 120 волонтерів. Здебільшого це українські канадці, які працюють у робітничих професіях, медицині та інженерії. Ментор зустрічається зі своїм підопічним щонайменше двічі на місяць упродовж пів року. Він допомагає шукати роботу, визнавати кваліфікацію, орендувати житло й заповнювати документи для державних установ.

Програму фінансує приватний фонд Prairie Bridges Foundation з Калгарі: він виділив на неї 250 тисяч доларів на два роки.

«Багато людей приїхали з сильним фахом, але не знають, як тут усе працює, а їм ніхто цього не пояснює. Наставник заощаджує місяці проб і помилок», — сказала координаторка програми Галина Мороз (Halyna Moroz).

Заявки від новоприбулих і майбутніх менторів приймають до 15 січня. Наступного року КУК планує поширити програму на Калгарі, якщо вистачить коштів.

Judge: Accuracy: all facts match the source (120 mentors, twice a month for six months, $250,000 over two years, Jan 15, Calgary expansion). Language: reads well. "заощаджує місяці" is slightly stiff; "економить" would be more natural. "робітничих професіях" is acceptable for "trades" but could be more precise. Usefulness: the body is clear and concise. The headline is vague: "не втрачати місяці на пошуки" doesn't say what is being searched for. "українцям" is too broad, since the program is only for CUAET newcomers. It is also more a neutral summary than the human tension the editor asked for. A stronger headline would use the newcomers' problem, such as skilled people with nobody to explain how things work. The post gives no way to apply, but the source has none, so this is not an error.

### ircc-cuaet-pr

**Українці з CUAET зможуть подати на PR, але ліміт — 10 000 заяв**

Міністерство імміграції, біженців і громадянства Канади (IRCC) відкриває новий шлях до постійного резидентства (PR) для українців, які приїхали за програмою CUAET. Про це відомство повідомило в четвер. Прийом заяв почнеться 2 березня.

Подати заяву зможуть ті, хто після приїзду за CUAET пропрацював у Канаді повний робочий день щонайменше рік. Потрібен також мовний тест: не нижче CLB 5 з англійської або NCLC 5 з французької. Членів родини, які перебувають у Канаді, можна вказати в тій самій заяві. Хто живе поза Квебеком, має й надалі планувати жити поза ним, бо Квебек сам відбирає іммігрантів. Міністерство прийме до 10 000 заяв.

Конгрес українців Канади (КУК) привітав рішення, але вважає ліміт замалим. З 2022 року за CUAET приїхали понад 300 000 українців, і, за даними організації, десятки тисяч із них досі мають тимчасовий статус.

Посібник із подання заяви та перелік потрібних документів міністерство оприлюднить за два тижні до старту.

Failed checks: form: title too long

Judge: Accuracy: all facts match the source (date, cap, work and language requirements, Quebec rule, KUK position, guide timing). Language: the headline's "подати на PR" is a colloquial calque, so "подати заяву на PR" would be better. "Міністерство" is used alone throughout instead of the glossary short form "міністерство імміграції Канади". "має й надалі планувати жити поза ним" is slightly awkward. Usefulness: the post is clear and has no padding, but the headline is a fairly neutral summary. It does not use the human reaction (the KUK saying the cap is too low, with tens of thousands still on temporary status) or the March 2 start. There is no practical next step, such as watching for the guide two weeks before opening. The body states the 10,000 cap twice (headline and body), which is mild repetition.

### statcan-population

**Кількість тимчасових резидентів у Канаді впала на 65 000, приріст населення сповільнився**

Населення Канади в третьому кварталі зросло лише на 0,2 %. Для цього періоду це найповільніший приріст з 2020 року, повідомило в середу Статистичне управління Канади (Statistics Canada). Станом на 1 жовтня в країні налічувалося 41,7 млн людей.

Приріст майже повністю забезпечили нові постійні резиденти. Кількість непостійних резидентів, до яких належать іноземні студенти й тимчасові працівники, скоротилася на 65 000. Спад настав після обмежень на видачу дозволів на навчання та змін у програмах тимчасової роботи, які Оттава оголосила за останні два роки. Федеральний уряд хоче, щоб частка тимчасових резидентів серед населення зменшилася.

Найшвидше серед провінцій зросла Альберта — на 0,5 %. В Онтаріо та Британській Колумбії приріст був нижчим за 0,1 %. Економісти зазначають, що повільніше зростання може послабити тиск на ціни оренди у великих містах. Водночас воно може загострити нестачу працівників у медицині та будівництві.

Judge: Accuracy: mostly faithful. Minor slip: "Ontario and BC grew by less than 0.1%" is rendered as "нижчим за 0,1 %", which is fine. The "найповільніший з 2020 року" is a slight distortion: the source says the slowest for that period since 2020, and the post does say "для цього періоду", so that is OK. "Федеральний уряд хоче, щоб частка зменшилася" is acceptable. "Спад настав після обмежень" implies a causal link a bit more strongly than the source's "follows". Language: mostly natural. "Спад настав" is slightly awkward, and "зросло лише" adds "only", which is an editorial slant. "нових постійних резидентів" does not use the glossary form (постійне резидентство), but the glossary applies to the term "permanent residence", which does not appear in full. "Непостійні резиденти" is a literal rendering of non-permanent residents. Usefulness: the headline is a neutral summary and does not follow the editorial note (tension, stakes, people). It is also 13 words, over the 12-word limit. The post gives no explicit "why it matters to you" for Ukrainians in Canada, such as students, workers, renters or those applying for PR. The economists' point is placed at the very end. The post is clear and has no padding.

### akwesasne-policing

**Поліція могавків і OPP спільно патрулюватимуть річку й траси та збудують відділок**

Рада могавків Аквесасне (Mohawk Council of Akwesasne) і Провінційна поліція Онтаріо (OPP) уклали п'ятирічну поліцейську угоду на 12 млн доларів. Про це рада повідомила в понеділок.

Поліцейська служба могавків Аквесасне (Akwesasne Mohawk Police Service) та OPP спільно патрулюватимуть річку й автотраси поблизу громади. Вона розташована на межі Онтаріо, Квебеку та штату Нью-Йорк. Гроші підуть також на новий відділок поліції на острові Корнуолл (Cornwall Island) і навчання восьми нових поліцейських. В OPP повідомили, що влітку патрулі зосередяться на боротьбі з контрабандою та безпеці на воді.

Верховна вождиня Лора Бенедикт (Laura Benedict) наголосила, що угода визнає: саме поліція могавків першою реагує на події в громаді. «Наші поліцейські знають ці води й ці родини. Тепер вони матимуть ресурси, щоб виконувати свою роботу», — сказала вона.

Judge: Accuracy: facts mostly match. Minor slips: "Grand Chief" rendered "Верховна вождиня" (acceptable but unglossed). "Highways" became "автотраси" (fine). "Спільно патрулюватимуть" attached to the OPP summer focus is fine. "Про це рада повідомила в понеділок" is correct. "Тепер вони матимуть" is a slight paraphrase inside a quote ("This gives them the resources"), so the quote is not exact. Language: generally natural. "Вона розташована на межі" is ambiguous, since "вона" may refer to the police service rather than the community, and the source says the community straddles the borders. "Поліція могавків" in the headline is loose; the glossary says "могавки (народ)". "Боротьба з контрабандою" is fine. Usefulness: the headline is a neutral procedural summary, which goes against the editorial note (it should show stakes or a human angle). It runs 11 words, so within the limit, but it does not name the $12M or the human angle. There is no explanation of why this matters to Ukrainians in Canada. The text has some quote-based human colour but is otherwise a plain summary.

### quebec-museum

**Монреальський музей після ремонту відкривається виставкою художниці з Харкова**

Музей сучасного мистецтва Монреаля (Musée d'art contemporain de Montréal) знову відчиняє двері для відвідувачів у суботу. Реконструкція будівлі на Place des Arts тривала чотири роки й коштувала 40 млн доларів.

Музей отримав додаткові 2000 квадратних метрів виставкових залів, новий вхід з боку вулиці Сент-Катрін і безкоштовну публічну терасу. Першої неділі кожного місяця вхід буде вільним.

Першою відкривається ретроспектива Катерини Лисенко (Kateryna Lysenko) — художниці, яка народилася в Харкові й живе в Монреалі з 1998 року. На виставці 60 робіт. Серед них — серія великих полотен, створених після її поїздки до рідного міста 2023 року. «Я хотіла, щоб люди бачили Харків як місто світла, студентів і музики, а не лише як місце з новин», — сказала Лисенко на попередньому показі в четвер.

Виставка триватиме до 12 квітня.

Judge: Accuracy: facts match the source. Minor issues: "ретроспектива" is not in the source, which calls it a "survey" (огляд), and "Першою відкривається" implies a sequence of exhibitions that the source doesn't state. "Катерина" is an invented Ukrainian rendering of Kateryna, and "Сент-Катрін" is a reasonable transliteration. "Знову відчиняє двері" is fine. Language: mostly natural. "Вхід буде вільним" is OK, and "безкоштовний вхід" would be more standard. "Поїздка до рідного міста 2023 року" is slightly awkward. Usefulness: the post is clear and has no padding, but it doesn't say why it matters to Ukrainians in Canada, such as the Kharkiv link, the practical details (address, hours, free Sunday), or how to get there. The headline is neutral and descriptive. It misses the editorial guidance to convey the key idea or the human reaction, such as Lysenko's wish to show Kharkiv as a city of light. It is 11 words long, which is within the limit. The opening date is given only as "Saturday", with no actual date.

### cra-ccb-tips

**Без декларації допомога на дітей припиниться в липні, навіть за нульового доходу**

Агенція доходів Канади (CRA) нагадала родинам: щоб канадська допомога на дітей (CCB) надходила без перерви, податкову декларацію треба подати до 30 квітня. Це стосується й тих, хто торік не мав доходу.

Розмір допомоги щороку в липні перераховують за чистим доходом родини за попередній рік. Якщо в агенції немає декларації обох батьків, виплати з липня припиняються, доки документ не подадуть і не опрацюють. Максимальна допомога на дитину до шести років зараз — 8 157 доларів на рік.

Що можна зробити:
• Перевірте, чи другий з батьків теж подав декларацію, навіть якщо торік він чи вона не мали доходу.
• Якщо ще не оформили CCB, отримайте номер соціального страхування (SIN) і подайте заяву через CRA My Account або поштою, з формами RC66 і RC66SCH.
• Якщо дохід невисокий, подайте декларацію безкоштовно через громадську податкову клініку, де працюють волонтери.
• Не відкладайте подання на останній день, щоб декларацію встигли опрацювати до липня.

Judge: Accuracy: the post says "2026 return... за торік" is fine, but "Розмір допомоги ... перераховують" is OK. Minor slips: the source says the maximum is for a child under six, and the post says "на дитину до шести років", which is OK. The post drops that the form RC66SCH covers residency status and income from outside Canada, which is fine. The "Що можна зробити" list adds an unsupported point: "Не відкладайте... щоб декларацію встигли опрацювати до липня". This is general advice but implies a processing guarantee not in the source. The tip to check whether the other parent filed is reasonable. The post says the clinics are for modest incomes, correctly. Headline: "навіть за нульового доходу" is a good hook, about 10 words, but it is somewhat procedural and not about people. It says payments stop in July without the return, but the source says they stop only if the CRA lacks a return for both parents, so the headline is slightly oversimplified. Language: mostly natural. "Агенція доходів Канади (CRA) нагадала" is good. "канадська допомога на дітей" is correct per the glossary, but the later "допомога на дитину" is slightly inconsistent. "Максимальна допомога ... зараз" is fine. "громадська податкова клініка" is a slightly calqued rendering of "community volunteer tax clinic". "Якщо ще не оформили CCB" is slightly clumsy. "отримайте номер... і подайте заяву" is okay. Missing: the source says SIN is needed before applying through My Account, which the post preserves. Missing detail: the 2026 tax year label is confusing in the source and the post avoids it.

### health-canada-recall-tips

**Не годуйте немовлят сумішшю Maple Meadow: три партії можуть містити бактерію**

Міністерство охорони здоров'я Канади (Health Canada) попередило, що три партії сухої дитячої суміші Maple Meadow можуть бути заражені бактерією Cronobacter. Йдеться про банки по 800 грамів, які найкраще вжити до червня 2027 року. Їх продавали в продуктових крамницях і аптеках по всій країні. Номери партій надруковані на денці кожної банки. Про випадки захворювання не повідомляли.

Інфекція Cronobacter трапляється рідко, але для новонароджених вона може бути серйозною. Особливо вразливі діти, народжені передчасно, і малюки з ослабленим імунітетом. Симптоми: гарячка, поганий апетит, незвичний плач і сильна млявість.

Годувати дітей такою сумішшю не можна. Банку можна повернути до крамниці, де її купили, і отримати гроші назад. Якщо після суміші в дитини з'явилися симптоми, одразу телефонуйте лікареві або на номер 811.

Що можна зробити:
• Огляньте вдома всі банки Maple Meadow по 800 грамів: перегляньте денце й дату «найкраще вжити до» та порівняйте номер партії з тими, що вказало міністерство.
• Відставте банку з відкликаної партії окремо від іншої суміші, щоб ніхто не використав її помилково, і віднесіть до крамниці.
• Якщо дитина вже пила таку суміш, стежте за її станом. За появи гарячки чи млявості телефонуйте лікареві або на номер 811.
• Щоб підібрати іншу суміш для немовляти, порадьтеся з лікарем чи фармацевтом.

Judge: Accuracy: the source doesn't say a list of lot numbers was published by the ministry. The post tells readers to "compare the lot number with those the ministry specified", but the source gives no lot numbers, so the reader has no way to do that. This is a minor invented or unsupported detail. "Про випадки захворювання не повідомляли" is acceptable. Source says "call a doctor or 811"; this is fine.
Language: mostly natural. "Відставте банку" is a bit awkward. "Банку можна повернути" is weaker than the source's directive. "Годувати дітей такою сумішшю не можна" is fine. "Телефонуйте лікареві" is OK. "Дата «найкраще вжити до»" is fine. "продуктових крамницях" is fine. Minor stylistic roughness only.
Usefulness: the headline is a fairly neutral warning, not about people or stakes, and "можуть містити бактерію" is vague (it doesn't name Cronobacter). It is 10 words, which is within the limit. The post repeats the symptoms and the 811 advice twice (in the body and in the list). It never says where to find the lot codes or that the audience should check the specific lots. The "Що можна зробити" list is mostly repetition. The advice to talk to a doctor or pharmacist about an alternative formula is safe and sensible.

### region-quebec-story

**Суд Квебеку залишив ліміт на нові дитсадки, хоча чекають 33 тисячі дітей**

Апеляційний суд Квебеку (Quebec Court of Appeal) визнав законним правило, за яким провінція видає не більш як 2000 нових дозволів на субсидовані дитсадки щороку. Коаліція батьківських організацій оскаржувала це обмеження, але безуспішно.

Рішення троє суддів ухвалили одностайно, його оприлюднили в четвер. Суд зазначив, що провінція має право сама планувати розвиток мережі дитсадків. За даними міністерства у справах сім'ї, у черзі на місце стоять близько 33 тисяч дітей.

Позивачі стверджували, що ліміт несправедливий щодо новоприбулих сімей, бо саме вони частіше опиняються у списках очікування.

Адвокат коаліції Марк-Андре Трембле (Marc-André Tremblay) повідомив, що його клієнти розглядають можливість оскаржити рішення у Верховному суді Канади. На це в них є 60 днів.

Judge: Accuracy: "одностайно" is a fair rendering of 3-0. "Не більш як 2000 ... щороку" matches the source. "У черзі на місце стоять" is OK. Minor slip: the source says the cap applies to new subsidized daycare permits, and the post is faithful, but "визнав законним" is a slight interpretive step (the court upheld the rule), and "безуспішно" is fine. "На це в них є 60 днів" is a slightly firmer claim than the source's "within the 60-day deadline"; it is acceptable but loses the point that the clients are only considering it. Language: mostly natural. "Дитсадки" is colloquial for subsidized daycare (the source says daycare/childcare, not kindergartens), which is a word-choice issue, and "дозволів на дитсадки" is a bit clumsy. "Позивачі" is imprecise because the coalition is the appellant. "Міністерство у справах сім'ї" is not the standard name; the source says Families Ministry. Usefulness: The headline is procedural and the link "хоча" is slightly artificial, and it doesn't speak about people, such as newcomer families, or give a human angle. The post gives no practical meaning for the readers, such as what the ruling means for newcomer parents on waiting lists. The newcomer point is buried in the third paragraph. The headline is 11 words, so within the limit.

### whole-story

**Вечірні курси англійської у Вінніпезі закриють: близько 300 українців втрачають заняття**

Організація Prairie Welcome Centre, яка допомагає новоприбулим у Вінніпезі, припиняє вечірні курси англійської з 31 березня. Через зміну в розподілі федеральних коштів грант центру цього року скоротили на 18%. Денні курси та семінари з пошуку роботи тривають.

Торік послугами центру скористалися близько 2400 новоприбулих. Приблизно 1100 із них приїхали з України за програмою CUAET, і близько 300 із цих українців ходять на вечірні заняття. Виконавча директорка центру Лена Гарт (Lena Hart) каже, що ввечері вчаться переважно ті, хто працює вдень. «Це люди з двома роботами й дітьми вдома. Саме їх ми втратимо», — сказала вона.

Слухачі, яких це стосується, можуть перейти на онлайн-курс від провінції. Він стартує 7 квітня, а реєстрація відкриється 3 березня. Інший варіант — стати в список очікування на денні курси.

Judge: Accuracy: all facts, numbers and dates match the source; the "300 Ukrainians" figure is correctly taken from the CUAET group. The CUAET glossary term is used correctly.
Language: mostly natural. "стати в список очікування" is slightly awkward; "записатися до списку очікування" is more idiomatic. "Слухачі" is a bit bureaucratic; "учасники курсів" or "студенти" would be warmer.
Usefulness: the body is clear and gives the practical dates and options. The headline is within 12 words and gives the stakes, but it reads like a neutral summary. It doesn't use the human angle the editors want, for example people working two jobs who will lose their only chance to study. The post doesn't say that the daytime waiting list may be long, but the source doesn't say that either.

