# Evaluation results

2026-12-24 · model `claude-sonnet-5-5` · prompts `4e66ce99` · 12/12 posts written · 1/1 bad sources held back · **1/13 passed every check** · 190 Claude calls · $3.84 ($0.320 per post)

| Check | Pass rate |
| --- | --- |
| facts | 83% |
| glossary | 100% |
| people | 100% |
| names_kept | 92% |
| language | 100% |
| form | 92% |
| reviewer | 100% |
| grounded | 100% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 3.75 |
| language | 4.00 |
| usefulness | 3.50 |
| headline | 4.25 |
| story | 3.08 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | 3/4/4 |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ucc-mentorship | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ircc-cuaet-pr | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| statcan-population | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 3/4/3 |
| quebec-museum | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| cra-ccb-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/3 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| guard-wrong-source | ✅ guard: held back | | | | | | | | |
| region-quebec-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 3/4/3 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| headline-key-idea | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | 3/4/4 |

## Details

### min-wage-mb

**Манітоба підвищить мінімальну зарплату до 16,50 долара за годину**

З 1 жовтня мінімальна зарплата в Манітобі зросте на 65 центів — до 16,50 долара за годину. Про це уряд провінції оголосив у вівторок.

Зарплату підвищують на рівень інфляції в провінції: цього вимагає закон, ухвалений 2023 року.

За словами міністра праці Деніела Моро, мінімальну зарплату отримують близько 40 тисяч працівників, здебільшого в магазинах і закладах харчування.

На пресконференції у Вінніпезі Моро сказав, що родинам досі дошкуляють високі ціни на продукти й оренду, а зарплати мають зростати разом із цінами.

Торгові палати Манітоби заявили, що малому бізнесу доведеться самому покривати ці витрати. Водночас вони попросили надалі раніше попереджати роботодавців про підвищення. За даними палат, багато їхніх компаній і так платять більше за мінімум, щоб залучити працівників.

Нова ставка буде нижчою, ніж у Британській Колумбії, але вищою, ніж у Саскачевані. З 1 жовтня роботодавці мають платити за новою ставкою всім працівникам, зокрема студентам і тим, хто працює неповний день.

Failed checks: names_kept: translated: Manitoba Chambers of Commerce

Judge: Accuracy: "Торгові палати Манітоби" is a mistranslation of the singular "Manitoba Chambers of Commerce", an organisation, and the post then says "їхніх компаній". The source says "many members", not "companies". "Попросили надалі раніше попереджати" is close to "more notice in future years", which is fine. The quote is turned into reported speech and the point that wages "keep in step with prices" is slightly altered to "wages must rise with prices". The source says employers must pay the new rate for "all hours worked from October 1", and the post turns this into "from October 1 employers must pay all workers". That is a slight shift. The rate comparison with BC and Saskatchewan is accurate.
Language: mostly natural. "Дошкуляють" is fine. "Пресконференція" is usually written "прес-конференція". "Закладах харчування" is a bit stiff. "Зарплату підвищують на рівень інфляції" is awkward and should be "відповідно до рівня інфляції". "Мінімальну зарплату отримують" is slightly clumsy.
Usefulness: it is clear and complete. It doesn't say who is affected, for example that workers will get 65 cents more per hour. It has no forward-looking end and finishes on a technical detail. The headline is fine, but it is a plain statement with no human angle.
Headline: natural, with one fact. The date is missing, and "підвищить" is fine.
Story: it is a correct retelling in the source's order. It has no strong lede about people. The Moro quote is paraphrased, so the quote that carries the story is lost. The ending is a detail, not what comes next. The editorial notes about photos and names don't apply here, as there is no private person and no photo is specified. Випусковий редактор: «Водночас вони попросили надалі раніше попереджати роботодавців про підвищення» → «Вони також попросили уряд надалі раніше попереджати роботодавців про підвищення»; «багато їхніх компаній і так платять більше за мінімум» → «багато компаній, які входять до палат, і так платять більше за мінімум»

### rcmp-deepfake

**Поліція попередила жителів Метро-Ванкувера про шахрайство з дипфейками під час онлайн-знайомств**

Канадська королівська кінна поліція (RCMP) попередила жителів Метро-Ванкувера про шахраїв, які знайомляться з людьми в інтернеті й виманюють гроші. Під час відеодзвінків вони видають себе за інших за допомогою штучного інтелекту. Від початку року 85 людей у регіоні заявили, що втратили разом 2,3 млн доларів.

Здебільшого шахрай знайомиться з жертвою в застосунку для знайомств або в соцмережі. Потім він проводить короткі відеодзвінки, під час яких підробляє обличчя і голос за допомогою дипфейку. Тож вигадана особа здається справжньою.

«Дзвінки здаються справжніми, тому ця схема така дієва», — сказала сержантка Прія Сандху з відділу фінансових злочинів RCMP у Сурреї. За її словами, увійшовши в довіру, шахраї починають просити гроші: нібито на лікування, на вигідну інвестицію або через те, що їхній банківський рахунок заблокували.

Поліція назвала ознаки шахрайства:
▪️ співрозмовник не може зустрітися наживо;
▪️ дзвінок раптово переривається, коли ви просите співрозмовника повернути голову;
▪️ у вас просять криптовалюту або подарункові картки.

Тим, хто вже надіслав гроші, поліція радить одразу звернутися до банку, а також повідомити місцеву поліцію і Канадський антишахрайський центр.

Judge: Accuracy: the lede says scammers "виманюють гроші" and the opening is fine, but "заявили" is close to "reported"; "нібито на лікування" narrows "medical emergency" a little (the word "emergency" is lost). "Від початку року" is correct. The source says RCMP warned residents, not just "поліція", which is fine. Language: mostly natural. "Тож вигадана особа здається справжньою" is a bit stiff. "Дієва" and "сказала сержантка" are OK. The quote is slightly flat and translated. The bullet list uses a "▪️" emoji, which is unusual. Headline: long and heavy ("шахрайство з дипфейками під час онлайн-знайомств"), a noun chain. It is not very concrete and has no numbers or people, so it is weak at making readers want to read. Story: the lede is a general warning, not the strongest fact (85 victims and 2.3 million dollars are pushed to the end of the paragraph). The post has no "what's next" beyond the advice, and the closing advice is fine. The Canadian Anti-Fraud Centre name is not in the glossary, so it is acceptable. Glossary use for RCMP is correct and woven in. Випусковий редактор: «Поліція попередила жителів Метро-Ванкувера про шахрайство з дипфейками під час онлайн-знайомств» → «Поліція Метро-Ванкувера попередила про шахраїв з дипфейками на сайтах знайомств»; «увійшовши в довіру, шахраї починають просити гроші: нібито на лікування, на вигідну інвестицію або через те, що їхній банківський рахунок заблокували» → «увійшовши в довіру, шахраї просять гроші: нібито на лікування, для вигідної інвестиції або через заблокований банківський рахунок»; «Дзвінки здаються справжніми, тому ця схема така дієва» → «Дзвінки виглядають справжніми, тому люди й вірять» або переказати без лапок; крім того, «здаються справжніми» повторює попереднє речення «вигадана особа здається справжньою»

### ucc-mentorship

**В Едмонтоні запустили програму наставництва для новоприбулих українців**

Рада Конгресу українців Канади (КУК) в Альберті запустила в Едмонтоні програму наставництва для українців, які приїхали до Канади за програмою CUAET. Допомагати їм шукати роботу, підтверджувати кваліфікацію, орендувати житло та заповнювати документи для державних установ будуть 120 волонтерів.

Наставники — переважно українці Канади. Серед них є робітники, медики та інженери. Кожен зустрічатиметься зі своїм підопічним щонайменше двічі на місяць упродовж шести місяців.

Координаторка програми Галина Мороз каже, що багато людей мають добрий фах, але не знають, як усе влаштовано в Канаді, і ніхто їм цього не пояснює. За її словами, наставник допомагає не витрачати місяці на спроби й помилки.

Програму фінансує приватний фонд Prairie Bridges Foundation із Калгарі. За два роки він виділить на неї 250 тисяч доларів.

Охочі отримати допомогу або стати наставниками можуть подати заявку до 15 січня. Наступного року рада планує поширити програму на Калгарі, якщо вистачить коштів.

Judge: Accuracy: "робітники" for "work in the trades" is a loose rendering (better "працюють у кваліфікованих робітничих професіях"). "Рада Конгресу українців Канади (КУК) в Альберті" is acceptable for the Alberta Provincial Council. "Mentors... 120" is correct; "до 15 січня" matches the source. Funding "за два роки він виділить" is fine (source says "committed over two years"). The "Prairie Bridges Foundation" name stays in Latin script, which is fine.
Language: mostly natural. The indirect-speech paraphrase of the quote is smooth but loses the voice of the quote. "Наставник допомагає не витрачати місяці на спроби й помилки" is slightly stiff. "Поширити програму на Калгарі" is okay, but "розширити" would be better.
Usefulness: it says who can apply and by when, but it gives no place or way to apply, since the source has none. The lede is a plain "launched a program" statement, not a person or a number.
Headline: natural, with one fact. It does not say CUAET and is a bit generic ("новоприбулих українців"). It would be stronger with a concrete number or a benefit, such as 120 volunteers.
Story: a correct retelling in the source's order. The lede is institutional and the strongest element (the quote) is paraphrased. The deadline is at the end, which is acceptable. Funding comes before the deadline and weakens the focus on what readers can do. There is no "Що можна зробити" block, but it isn't required. Випусковий редактор: «Допомагати їм шукати роботу, підтверджувати кваліфікацію, орендувати житло та заповнювати документи для державних установ будуть 120 волонтерів» → «120 волонтерів допомагатимуть їм шукати роботу й житло, підтверджувати кваліфікацію та заповнювати документи для державних установ» (присудок «допомагати… будуть» розірваний довгим переліком)

### ircc-cuaet-pr

**Канада відкриє нову програму постійного резидентства для українців, які приїхали за CUAET**

Міністерство імміграції, біженців і громадянства Канади (IRCC) з 2 березня відкриє нову програму постійного резидентства (PR) для українців, які приїхали за програмою CUAET. Про це міністерство оголосило в четвер. За програмою приймуть до 10 000 заявок.

Щоб податися, потрібно після приїзду за CUAET пропрацювати в Канаді щонайменше рік на повну ставку. Також треба скласти мовний тест: з англійської — не нижче рівня CLB 5, з французької — не нижче NCLC 5. Члени родини, які перебувають у Канаді, можуть подати заявку разом із головним заявником. Ті, хто подає заявку за межами Квебеку, мають і надалі планувати жити поза цією провінцією: Квебек сам відбирає іммігрантів.

Конгрес українців Канади (КУК) привітав рішення, але вважає, що 10 000 заявок — це замало. З 2022 року за CUAET приїхало понад 300 000 українців. За словами КУК, десятки тисяч із них досі мають тимчасовий статус.

За два тижні до відкриття програми міністерство імміграції Канади опублікує інструкцію, як подати заявку, і список потрібних документів.

Відкриті питання:
▪️ Що буде із заявками, поданими понад ліміт у 10 000, і чи збільшать його?
▪️ Як міністерство розглядатиме заявки: у порядку надходження чи за іншим принципом?
▪️ Що робити людям, які живуть у Квебеку або планують там жити?

Judge: Accuracy: facts match the source (2 March, 10,000, one year full-time, CLB 5/NCLC 5, family, Quebec, КУК, 300,000, guide two weeks before). Minor slips: "відкриє з 2 березня" is OK; "приймуть до 10 000 заявок" fine; "після приїзду за CUAET пропрацювати" okay. "Квебек сам відбирає іммігрантів" is a mild paraphrase of "runs its own selection". Bigger problem: the "Відкриті питання" section is not from the source; it's speculation/padding and raises questions the source doesn't address (processing order, what happens beyond the cap), so it is not supported by the material. Language: mostly natural, but "Міністерство... оголосило" repeated, "Про це міністерство оголосило в четвер" is fine; "програма CUAET" repeated; "PR" in brackets OK per glossary; "інструкцію" for "application guide" is a slight calque; "міністерство імміграції Канади" is used twice in the same way. "Ті, хто подає заявку за межами Квебеку, мають і надалі планувати жити поза цією провінцією" is slightly clumsy (source says intend to live outside Quebec, not "continue"). Headline: the headline is a long, natural sentence with one fact but uses untranslated CUAET without "програма", is not about people, and is not concrete (no date or 10,000 cap); "нову програму постійного резидентства" is fine but a bit dry. Story: lede is a plain retelling of the announcement; the cap/КУК criticism (10,000 vs 300,000) is the news tension but is placed late; ends with the guide publication (good), but then adds the open-questions list, which weakens the ending and has no practical "what's next" for readers. Mention of IRCC glossary form is correct; glossary-woven first mention is fine. Випусковий редактор: «Канада відкриє нову програму постійного резидентства для українців, які приїхали за CUAET» → «Канада відкриє нову програму постійного резидентства для українців з CUAET» (коротше, без підрядного речення); «Про це міністерство оголосило в четвер. За програмою приймуть до 10 000 заявок.» → «За нею приймуть до 10 000 заявок, оголосило міністерство в четвер.» (зайвий зачин «Про це…» і повтор слова «програма»); «Ті, хто подає заявку за межами Квебеку, мають і надалі планувати жити поза цією провінцією: Квебек сам відбирає іммігрантів.» → «Програма розрахована на тих, хто живе і планує надалі жити за межами Квебеку: ця провінція сама відбирає іммігрантів.» (калька, незграбне «мають планувати»); «Що буде із заявками, поданими понад ліміт у 10 000, і чи збільшать його?» → «Що буде із заявками понад ліміт у 10 000 і чи збільшать цей ліміт?» (зайвий дієприкметник, займенник далеко від іменника)

### statcan-population

**Населення Канади за третій квартал зросло лише на 0,2 %**

Населення Канади в третьому кварталі зросло на 0,2 % — це найповільніше зростання для цього періоду з 2020 року, повідомило в середу Статистичне управління Канади (Statistics Canada). За оцінкою управління, 1 жовтня в країні жило 41,7 мільйона людей.

Населення збільшилося майже виключно завдяки тим, хто отримав статус постійного резидента (PR). Тимчасових резидентів, зокрема міжнародних студентів і тимчасових іноземних працівників, навпаки, поменшало на 65 тисяч.

Їхня кількість скоротилася після того, як федеральний уряд за останні два роки обмежив видачу дозволів на навчання та змінив програми для тимчасових працівників. Уряд заявив, що хоче зменшити частку тимчасових резидентів серед населення.

Серед провінцій найшвидше зросло населення Альберти — на 0,5 %. В Онтаріо та Британській Колумбії воно збільшилося менш ніж на 0,1 %.

Економісти зазначили, що повільніше зростання населення може послабити тиск на ціни оренди житла у великих містах. Водночас може посилитися нестача працівників у медицині та будівництві.

Failed checks: facts: missing: 41,7 млн

Judge: Accuracy: small slip: the source says "Ottawa has said" and the post says "the federal government/Уряд заявив", which is acceptable. "Зростання ... лише" adds a slight editorial tone in the headline. The post says "наймовільніше для цього періоду з 2020" - fine. "ціни оренди" vs "rents" is OK. Glossary: the post uses "статус постійного резидента (PR)" instead of the required "постійне резидентство (PR)", so that term is not used as prescribed. Language: "Їхня кількість скоротилася після того, як..." is a bit stiff; "поменшало" is fine; "(PR)" in brackets is unneeded. Usefulness/story: it is a straight retelling of the article. It does not say what this means for Ukrainians in Canada, such as students or workers on temporary status. The lede is a statistic with no sense of what changes. There is no "what's next" ending, and it ends on economists' views. The headline is a plain natural sentence with one fact, but it's dry and not very compelling. Випусковий редактор: «Населення збільшилося майже виключно завдяки тим, хто отримав статус постійного резидента (PR)» → «Населення збільшилося майже виключно завдяки новим постійним резидентам» (абревіатура PR далі не потрібна); «Їхня кількість скоротилася після того, як федеральний уряд за останні два роки обмежив видачу дозволів на навчання» → «Тимчасових резидентів поменшало після того, як федеральний уряд обмежив видачу дозволів на навчання» («за останні два роки» не в'яжеться з «після того, як»); «Економісти зазначили, що повільніше зростання населення може послабити тиск на ціни оренди житла у великих містах» → «На думку економістів, через повільніше зростання населення оренда житла у великих містах може дорожчати не так швидко» (калька «послабити тиск на ціни»)

### akwesasne-policing

**Могавки Аквесасне домовилися з поліцією Онтаріо про спільне патрулювання**

Рада могавків Аквесасне та Провінційна поліція Онтаріо (OPP) підписали п'ятирічну угоду на 12 млн доларів про спільне патрулювання. Про це в понеділок повідомила рада. Поліцейська служба могавків Аквесасне й OPP разом патрулюватимуть річку та дороги поблизу громади, розташованої на межі Онтаріо, Квебеку й штату Нью-Йорк.

Кошти також підуть на новий відділок поліції на острові Корнуолл і на навчання восьми нових поліцейських.

За словами головної вождині Лори Бенедикт, угода підтверджує, що на виклики в громаді першою реагує поліція могавків. «Наші поліцейські знають ці води й ці родини. Тепер вони матимуть ресурси, щоб виконувати свою роботу», — додала вона.

В OPP повідомили, що спільні патрулі передусім боротимуться з контрабандою, а влітку дбатимуть про безпеку на воді.

Judge: Accuracy: the source says the Mohawk police are "the first responders" and that the agreement "recognizes" this. The post says "підтверджує, що на виклики в громаді першою реагує поліція могавків", which is a slight reinterpretation. The post says "Тепер вони матимуть ресурси" for "This gives them the resources", which is acceptable. "Могавки Аквесасне" in the headline treats the community as the people. The council is the Mohawk Council of Akwesasne, so "Рада могавків Аквесасне" is fine. The headline leaves out the $12 million and the five years, so it is vague, and it says "поліцією Онтаріо" where the body says Провінційна поліція Онтаріо. The post gives the OPP's full name and abbreviation as the glossary requires. Language: mostly natural. "головної вождині" is awkward, since "Grand Chief" is better as "верховна/головна вождиня", and "Лори Бенедикт" is fine. "боротимуться з контрабандою" is a bit loose for "focus on smuggling". Usefulness and story: the lede is a retelling and has no concrete hook such as the number of officers or the new station. There is no "what's next", for example when the station will be built. It doesn't explain why this matters to Ukrainians in Canada, but it also doesn't invent a reason. The order is acceptable. The quote is placed well, and the post is short and without padding. Випусковий редактор: «Рада могавків Аквесасне та Провінційна поліція Онтаріо (OPP) підписали п'ятирічну угоду на 12 млн доларів про спільне патрулювання. Про це в понеділок повідомила рада.» → «Рада могавків Аквесасне та Провінційна поліція Онтаріо (OPP) підписали п'ятирічну угоду на 12 млн доларів про спільне патрулювання, повідомила рада в понеділок.»; «Кошти також підуть на новий відділок поліції на острові Корнуолл і на навчання восьми нових поліцейських.» → «За ці гроші також збудують відділок поліції на острові Корнуолл і навчать вісьмох нових поліцейських.»

### quebec-museum

**Музей сучасного мистецтва Монреаля відкриється виставкою художниці з Харкова**

Музей сучасного мистецтва Монреаля у суботу знову відкриється для відвідувачів після реконструкції, яка тривала чотири роки й коштувала 40 млн доларів. Першою в оновленому музеї покажуть ретроспективу художниці Катерини Лисенко.

Лисенко народилася в Харкові, а з 1998 року живе в Монреалі. На виставці покажуть 60 її робіт. Серед них — серія великих полотен, які вона написала після поїздки до рідного міста у 2023 році.

У четвер, на передпоказі, художниця розповіла, яким хоче показати Харків. «Я хотіла, щоб люди побачили Харків як місто світла, студентів і музики, а не лише як місто з новин», — сказала вона.

Під час реконструкції будівлю музею на Place des Arts розширили: виставкових залів побільшало на 2 тисячі квадратних метрів. Також облаштували новий вхід з боку вулиці Сент-Катрін і терасу, відкриту для всіх безкоштовно.

У першу неділю кожного місяця вхід до музею безкоштовний. Виставка Лисенко триватиме до 12 квітня.

Failed checks: facts: missing: 60 (робіт|творів)

Judge: Accuracy: facts match (4 years, $40M, 2,000 m², 1998, 60 works, 2023, April 12, free first Sunday). Minor slips: "Першою ... покажуть ретроспективу" — source says "survey", fine, but "відкриється виставкою" in the headline is loose, since the museum reopens and the exhibition is the opening show. "Побільшало на 2 тисячі кв. м" is OK. The terrace is described as free and public, which matches. Language: mostly natural. "Побільшало" is slightly colloquial. "Place des Arts" is left in Latin without explanation, and "вулиці Сент-Катрін" is fine. Calque-like "місто з новин" is faithful to the quote but a bit stiff. Headline: natural, one fact, no private name. "Відкриється" is a bit off, since the museum reopens after renovation, so "знову відкриється" would be better. Story: the lede is the reopening with figures, and the Ukrainian angle comes second. A stronger lede would open on the Kharkiv artist and the Ukrainian connection, which is what matters to this audience. The post ends on practical info (free Sunday, end date), which is fine. The quote is placed away from the exhibition details. No practical info on how to visit, such as the address or hours, but none is in the source. Випусковий редактор: «Першою в оновленому музеї покажуть ретроспективу художниці Катерини Лисенко» → «Першою в оновлених залах покажуть ретроспективу художниці Катерини Лисенко, яка народилася в Харкові» (зв'язок із Харковом, винесений у заголовок, варто дати вже у вступі; тоді другий абзац почати: «Лисенко живе в Монреалі з 1998 року»); «У четвер, на передпоказі, художниця розповіла, яким хоче показати Харків. «Я хотіла, щоб люди побачили Харків…», — сказала вона» → «Я хотіла, щоб люди побачили Харків як місто світла, студентів і музики, а не лише як місто з новин», — сказала художниця на передпоказі в четвер (підводка повторює цитату); «терасу, відкриту для всіх безкоштовно» → «терасу з вільним входом для всіх»

### cra-ccb-tips

**Родинам без податкової декларації з липня припинять виплати на дітей**

Агенція доходів Канади (CRA) нагадала родинам, що навіть ті, хто торік не мав доходу, мають до 30 квітня подати податкову декларацію. Інакше з липня вони не отримуватимуть канадської допомоги на дітей (CCB).

Щороку в липні розмір допомоги перераховують відповідно до чистого доходу родини за попередній рік. Якщо хоча б один із батьків не подасть декларації, виплати припинять. Їх відновлять, коли агенція отримає й опрацює документи. За даними CRA, максимальна допомога на дитину до шести років зараз становить 8157 доларів на рік.

Новоприбулі, які ще не оформили допомогу, можуть подати заяву в особистому кабінеті My Account на сайті CRA, коли отримають номер соціального страхування (SIN). Також можна надіслати поштою форми RC66 і RC66SCH.

Родинам із невисокими доходами безкоштовно подати декларацію допоможуть волонтери громадських клінік.

Що можна зробити:
• Нагадайте партнерові чи партнерці, що кожен із батьків має подати свою декларацію до 30 квітня, навіть без доходу.
• Новоприбулі спершу отримують номер соціального страхування (SIN), а тоді подають заяву на допомогу в особистому кабінеті CRA My Account.
• Для заяви поштою заповніть форму RC66 і додайте RC66SCH, де питають про резидентство та доходи за межами Канади.
• Якщо дохід невисокий, зверніться до громадської клініки: волонтери там безкоштовно допоможуть подати декларацію.

Judge: Facts match the source (30 April deadline, July recalculation, both parents, RC66/RC66SCH, $8,157, volunteer clinics); glossary terms are used correctly and once. Problems: the "Що можна зробити" list mostly repeats the body (SIN/My Account, RC66, clinics), which is padding. The lede is a plain "CRA reminded" with no concrete consequence or person. The post doesn't end on what happens next. The 8157 figure is dropped in without context. Language is mostly natural, but "громадських клінік" and "Нагадайте партнерові чи партнерці" read a little stiff. The headline is clear and has one fact, but "без податкової декларації" is a bit absolute. It doesn't say that a return is needed from both parents. Випусковий редактор: «Родинам без податкової декларації з липня припинять виплати на дітей» → «Родинам, які не подадуть податкову декларацію, припинять виплати на дітей»; «навіть ті, хто торік не мав доходу, мають до 30 квітня подати податкову декларацію» → «подати податкову декларацію до 30 квітня треба навіть тим, хто торік не мав доходу» (повтор «не мав — мають»); «розмір допомоги перераховують відповідно до чистого доходу родини» → «розмір допомоги перераховують залежно від чистого доходу родини»; «волонтери громадських клінік» → «волонтери безкоштовних податкових консультацій» (калька: українською «клініка» — це медичний заклад); «зверніться до громадської клініки: волонтери там безкоштовно допоможуть подати декларацію» → «зверніться до волонтерів, які безкоштовно допомагають подати декларацію»; «додайте RC66SCH, де питають про резидентство та доходи за межами Канади» → «додайте форму RC66SCH, у якій треба вказати статус резидента й доходи за межами Канади»

### health-canada-recall-tips

**У Канаді відкликали три партії дитячої суміші Maple Meadow**

Міністерство охорони здоров'я Канади (Health Canada) закликало батьків не годувати немовлят сухою сумішшю Maple Meadow із трьох партій, бо в ній може бути бактерія Cronobacter. Це банки по 800 грамів, які продавали в продуктових крамницях і аптеках по всій країні.

На відкликаних банках вказано, що суміш найкраще спожити до червня 2027 року. Код партії надрукований на денці. Про випадки захворювання не повідомляли.

Інфекція Cronobacter трапляється рідко, але може бути небезпечною для новонароджених, особливо недоношених або з ослабленим імунітетом. Її симптоми — гарячка, незвичний плач, млявість і поганий апетит.

Суміш слід віднести до крамниці, де її купили: там повернуть гроші. Якщо після суміші в дитини з'явилися симптоми, батькам варто негайно звернутися до лікаря або зателефонувати на номер 811.

Що можна зробити:
• Огляньте домашні запаси: знайдіть банки Maple Meadow по 800 г і прочитайте код партії та дату на денці.
• Відкладіть окремо банку, у якій не певні, щоб її випадково не використали, і не годуйте з неї дитину.
• Банку з відкликаної партії не викидайте: віднесіть її до крамниці, де купили, і поверніть гроші.
• Стежте за дитиною, яка вже пила цю суміш: за гарячки, млявості чи незвичного плачу одразу телефонуйте лікареві або на 811.

Judge: Accuracy: the body is faithful, but the action list adds details not in the source. It tells readers to check "the date on the bottom" of the can, but the source says only the lot code is on the bottom, and the best-before date location isn't stated. It also adds "set aside a can you're unsure of", which is a mild extra. "Не викидайте" is reasonable advice, but it isn't in the source. The glossary form is used correctly. Language: mostly natural. "Гроші повернуть" is fine. "Не повідомляли" is slightly stiff. "Найкраще спожити до" is okay. "Банки по 800 грамів" and "Health Canada" in brackets are acceptable. Some phrasing is a bit translated, for example "закликало батьків не годувати". Usefulness: clear and practical, but the post doesn't give the lot numbers or say where to find them, and the source doesn't give them either. The post could say so. The action list repeats the body (return to store, call 811, symptoms). Headline: natural, one fact, no name. "Відкликали" with no agent is fine. It doesn't say why (possible bacteria), which would make it stronger. Story: the lede is a standard retelling. It doesn't open with the main risk or what parents must do. The order is the same as the source. The ending is a repeat of the advice, not what's next. There's no quote. Випусковий редактор: «На відкликаних банках вказано, що суміш найкраще спожити до червня 2027 року» → «Термін придатності на відкликаних банках — до червня 2027 року» (калька); «Якщо після суміші в дитини з'явилися симптоми» → «Якщо дитина пила цю суміш і в неї з'явилися симптоми»; «Відкладіть окремо банку, у якій не певні, щоб її випадково не використали, і не годуйте з неї дитину» → «Якщо не впевнені, чи банка з відкликаної партії, відкладіть її окремо й не годуйте з неї дитину»; «віднесіть її до крамниці, де купили, і поверніть гроші» → «віднесіть її до крамниці, де купили: там вам повернуть гроші» (зараз виходить, що гроші повертає покупець)

### region-quebec-story

**Суд дозволив Квебеку й далі обмежувати кількість нових субсидованих дитсадків**

Апеляційний суд Квебеку в четвер відхилив скаргу коаліції батьківських організацій на обмеження для субсидованих дитсадків. Провінція й надалі видаватиме не більше 2000 нових дозволів на рік. Троє суддів ухвалили рішення одноголосно.

Коаліція стверджувала, що ліміт несправедливий щодо новоприбулих, бо такі родини частіше стоять у списках очікування. Суд із цим не погодився і визнав, що провінція має право планувати розширення мережі дитсадків.

За даними Міністерства у справах сімей, місця в дитсадку чекають близько 33 000 дітей.

Адвокат коаліції Марк-Андре Трамбле повідомив, що його клієнти розглядають можливість оскаржити рішення у Верховному суді Канади. Подати скаргу можна протягом 60 днів.

Judge: Accuracy: "Подати скаргу можна протягом 60 днів" is a bit loose (source: considering an appeal within a 60-day deadline). "Одноголосно" is fine for 3-0. "Не більше 2000 нових дозволів на рік" is OK, but the source says "caps the number of new subsidized daycare permits", and the post adds that the province "will continue" issuing them, which is a mild extrapolation. "Субсидовані дитсадки" is a slight shift: the cap is on permits, not on daycares. The headline says "обмежувати кількість нових дитсадків", but the cap is on permits. "Місця в дитсадку чекають" is fine for the waiting list. Language: mostly natural. "Розглядають можливість оскаржити" and "ухвалили рішення" are a bit stiff. "Новоприбулих" is acceptable. Usefulness and story: the lede is a dry court-result summary and doesn't use the strongest hook, the 33,000 children on the waiting list. That figure is buried. There is no explanation of why this matters to newcomer families, which the audience would care about. The ending on the 60-day deadline is OK as a "what's next", but the deadline sentence is vague about who is deciding. The headline is natural, but it has no human angle and "дитсадків" vs "дозволів" is imprecise. Випусковий редактор: «Суд дозволив Квебеку й далі обмежувати кількість нових субсидованих дитсадків» → «Суд дозволив Квебеку обмежувати кількість нових субсидованих дитсадків»; «відхилив скаргу коаліції батьківських організацій на обмеження для субсидованих дитсадків» → «відхилив скаргу коаліції батьківських організацій на обмеження кількості нових субсидованих дитсадків»; «визнав, що провінція має право планувати розширення мережі дитсадків» → «визнав, що провінція має право сама визначати, як розширювати мережу дитсадків»; «його клієнти розглядають можливість оскаржити рішення у Верховному суді Канади» → «його клієнти можуть оскаржити рішення у Верховному суді Канади»

### whole-story

**Близько 300 українців у Вінніпезі втратять вечірні курси англійської мови**

Центр для новоприбулих Prairie Welcome Centre у Вінніпезі з 31 березня припинить вечірні курси англійської мови. Цього року центру скоротили грант на 18% після того, як змінився розподіл федеральних коштів на підтримку новоприбулих.

Рішення зачепить і українців. Торік центр допоміг близько 2400 новоприбулим, і приблизно 1100 із них приїхали з України за програмою CUAET. Близько 300 українців ходять на вечірні заняття.

Денні курси й семінари з пошуку роботи центр збереже. Увечері вчаться переважно ті, хто вдень працює. Директорка центру Лена Гарт каже:

«Ці студенти працюють на двох роботах, а вдома в них діти. Саме їх ми втратимо».

Студенти вечірніх груп можуть перейти на провінційний онлайн-курс або стати в чергу на денні курси. Реєстрація на онлайн-курс відкриється 3 березня, заняття почнуться 7 квітня.

Що ще невідомо:
▪️ Чи вистачить місць у денних групах для тих, хто стане в чергу, і скільки доведеться чекати?
▪️ Чи підійде онлайн-курс людям, які вдень працюють і мають дітей, і чи вистачить на ньому місць?
▪️ Що робити тим, хто не зможе вчитися ні вдень, ні онлайн?
▪️ Чи відновлять вечірні курси, якщо зміниться фінансування?

Judge: Facts, numbers and dates match the source; the CUAET name follows the glossary. Problems: (1) The "Що ще невідомо" list is the writer's own speculation, not in the source. It repeats points already made and adds nothing. The question about restoring evening classes if funding changes has no basis in the source. (2) The post ends on open questions, not on the practical next step. The key dates (registration on March 3, online class on April 7) sit mid-text and there is no clear "what to do". (3) The headline is natural and has one fact, but "втратять" slightly overstates things, because students have alternatives. "Центр допоміг 2400" is a mild rewording of "served". (4) Language is mostly natural. "Центр для новоприбулих Prairie Welcome Centre" and "семінари з пошуку роботи" are slightly stiff. The quote is fine. Випусковий редактор: «Цього року центру скоротили грант на 18% після того, як змінився розподіл федеральних коштів на підтримку новоприбулих» → «Цього року центру скоротили грант на 18%, бо федеральні кошти на підтримку новоприбулих розподілили по-новому»; «Рішення зачепить і українців. Торік центр допоміг близько 2400 новоприбулим, і приблизно 1100 із них приїхали з України за програмою CUAET. Близько 300 українців ходять на вечірні заняття» → «На вечірні заняття ходять близько 300 українців. Торік центр допоміг приблизно 2400 новоприбулим, з них близько 1100 приїхали з України за програмою CUAET» (головне для читача — спершу); «Денні курси й семінари з пошуку роботи центр збереже. Увечері вчаться переважно ті, хто вдень працює. Директорка центру Лена Гарт каже:» → «Денні курси й семінари з пошуку роботи центр збереже, але ввечері вчаться переважно ті, хто вдень працює. Директорка центру Лена Гарт сказала:» (між реченнями бракує зв'язку); «Чи вистачить місць у денних групах для тих, хто стане в чергу, і скільки доведеться чекати?» → «Чи вистачить місць у денних групах і скільки доведеться чекати в черзі» (після «Що ще невідомо:» знаки питання в усіх пунктах зайві)

### headline-key-idea

**«Мені не потрібні ваші 2000 доларів»: фермерка з Онтаріо не пустила геодезистів на свою землю**

Федеральна компанія Northline пропонує власникам ділянок у графстві Грей в Онтаріо 2000 доларів, щоб вони пустили на свою землю геодезистів. Компанію створили, щоб спланувати й збудувати пасажирську залізницю Оуен-Саунд — Торонто. Тепер вона розсилає власникам нові листи з цією пропозицією. Вона пояснює, що без польових досліджень не зможе обрати маршрут.

Фермерка Рут Кімбол з околиць Маркдейла підписувати лист відмовилася. «Мені не потрібні ваші 2000 доларів. Ця ферма належить моїй родині вже 110 років», — сказала вона. Група мешканців Stop the Northline Route, яка виступає проти проєкту, стверджує, що деяким власникам пропонували до 8000 доларів.

У Northline наголошують, що власники можуть відмовитися, а без їхньої письмової згоди ділянок не обстежуватимуть. Із запитаннями власники можуть телефонувати до земельного відділу компанії.

Що можна зробити:
• Не підписуйте лист одразу: уважно прочитайте його й дайте собі час на роздуми.
• Зателефонуйте до земельного відділу Northline та запишіть дату розмови й ім'я працівника.
• Перед підписом з'ясуйте, що саме дозволяєте: лише польові обстеження чи щось більше. Просіть відповіді письмово.
• Якщо маєте сумніви щодо своїх прав власника, порадьтеся з юристом, який працює із земельними питаннями.

Failed checks: form: title too long

Judge: Accuracy: the source says Kimball "has not signed", not that she refused or turned surveyors away. The headline says she "не пустила геодезистів на свою землю", and the body says she "відмовилася" signing. Both overstate this. Headline: it is a quote, a colon and then a claim, which is the label-with-colon pattern the editors rejected. It also carries the overstated claim. The name is correctly kept out of the headline. Language: mostly natural. «Вона» is repeated in consecutive sentences with unclear referents (company or letters). «Вона пояснює, що без польових досліджень не зможе обрати маршрут» is slightly stiff. The group name is left in English, which is fine. Story: the lede is the offer. The best quote comes in the second paragraph. The post ends with a generic advice list, not what happens next. The advice itself is safe and general, with no invented specifics. The source gives no number or deadline for the land office, and the post adds none. Випусковий редактор: Заголовок: «Мені не потрібні ваші 2000 доларів»: фермерка з Онтаріо не пустила геодезистів на свою землю» → «Фермерка з Онтаріо не пустила на свою землю геодезистів майбутньої залізниці» (цитата вже є в тексті, а в заголовку досить одного факту); Перше речення не містить новини із заголовка: «Федеральна компанія Northline пропонує власникам ділянок у графстві Грей в Онтаріо 2000 доларів, щоб вони пустили на свою землю геодезистів» → «Фермерка з графства Грей в Онтаріо відмовилася пустити на свою землю геодезистів, які обстежують місцевість для майбутньої залізниці. Федеральна компанія Northline пропонує власникам ділянок за такий дозвіл 2000 доларів»; «Тепер вона розсилає власникам нові листи з цією пропозицією. Вона пояснює, що без польових досліджень не зможе обрати маршрут» → «Тепер Northline розсилає власникам нові листи з цією пропозицією і пояснює, що без обстеження ділянок не зможе обрати маршрут»; «Фермерка Рут Кімбол з околиць Маркдейла підписувати лист відмовилася» → «Рут Кімбол, яка має ферму поблизу Маркдейла, відмовилася підписати згоду»; «Із запитаннями власники можуть телефонувати до земельного відділу компанії» → прибрати: це повторює пораду зі списку нижче

