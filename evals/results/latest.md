# Evaluation results

2026-12-23 · model `claude-sonnet-5-5` · prompts `0dc9771e` · 5/5 posts written · 0/0 bad sources held back · **1/5 passed every check** · 60 Claude calls · $0.96 ($0.193 per post)

| Check | Pass rate |
| --- | --- |
| facts | 80% |
| glossary | 80% |
| people | 100% |
| names_kept | 80% |
| language | 100% |
| form | 100% |
| reviewer | 80% |
| grounded | 80% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 4.20 |
| language | 4.00 |
| usefulness | 3.60 |
| headline | 3.80 |
| story | 3.40 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| rcmp-deepfake | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | 3/4/4 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |

## Details

### min-wage-mb

**Мінімальна зарплата в Манітобі зросте до 16,50 долара на годину**

З 1 жовтня найменша ставка в провінції збільшиться на 65 центів. Про це уряд Манітоби оголосив у вівторок.

Мінімальна зарплата в провінції залежить від місцевої інфляції. Так вимагає закон, ухвалений у 2023 році.

За словами міністра праці Деніела Моро, мінімальну зарплату отримують близько 40 тисяч працівників, здебільшого в магазинах і закладах харчування. На пресконференції у Вінніпезі він сказав, що родинам і досі непросто через ціни на продукти та оренду. Тому ставку підвищують, щоб зарплати встигали за цінами.

У Торгово-промисловій палаті Манітоби зазначили, що нові витрати ляжуть на малий бізнес. Палата попросила владу в наступні роки попереджати роботодавців завчасно. За її словами, багато підприємців, які до неї входять, і так платять більше за мінімум, щоб залучити працівників.

Мінімальна зарплата в Манітобі й надалі буде нижчою, ніж у Британській Колумбії, але вищою, ніж у Саскачевані.

Роботодавці мають платити за новою ставкою за всі відпрацьовані години. Це стосується і студентів, і тих, хто працює неповний робочий день.

Failed checks: names_kept: translated: Manitoba Chambers of Commerce

Judge: Facts match the source. Minor language issues: "залежить від місцевої інфляції" is a bit loose and bureaucratic (the source says the increase is tied to inflation); "платять більше за мінімум" is slightly awkward; "Про це уряд… оголосив" is a bit stiff. The minister's quote is paraphrased and not used as a vivid quote. The headline is clear but has no date (1 жовтня) or people angle. The lede restates the headline, and the post doesn't say who gains (about 40,000 workers) up front. The ending is a practical rule about employers, not what's next, and the "from October 1" point is not repeated there.

### rcmp-deepfake

**Любовні шахраї виманили в жителів Метро Ванкувера 2,3 млн доларів**

Вісімдесят п'ять жителів Метро Ванкувера цього року втратили через любовні шахрайства 2,3 млн доларів. Про це попередила поліція RCMP.

Здебільшого шахрай знайомиться з жертвою в застосунку для знайомств або в соцмережах. Потім вони влаштовують короткі відеодзвінки, у яких за допомогою штучного інтелекту підмінюють обличчя і голос. Підроблені обличчя й голос виглядають переконливо, тож людина вірить, що спілкується з реальною особою.

«Дзвінки виглядають справжніми, і саме через це такі шахрайства так добре працюють», — сказала сержантка Прія Сандгу з відділу фінансових злочинів RCMP у Саррі. За її словами, коли довіра вже є, злочинці просять гроші. Причини бувають різні: термінове лікування, заблокований банківський рахунок або вигідне вкладення грошей.

Поліція назвала ознаки, на які варто зважати:
— співрозмовник не може зустрітися наживо;
— він різко завершує дзвінок, коли його просять повернути голову;
— він просить криптовалюту або подарункові картки.

Тим, хто вже надіслав гроші, поліція радить негайно звернутися до свого банку. Також треба повідомити місцеву поліцію і Канадський антишахрайський центр (Canadian Anti-Fraud Centre).

Failed checks: facts: missing: 85; glossary: not used: Канадська королівська кінна поліція (RCMP); reviewer: Немає в джерелі: Priya Sandhu is a woman (the draft uses the feminine form «сержантка»).; grounded: 1 of 13 facts not found in the source

Judge: Accuracy: the surname is changed. The source says Sandhu, and the post has «Сандгу», which is a wrong transliteration (it should be «Сандгу» or «Сандху»). Calling it an error is borderline, but the name is rendered unreliably. The post also says "Здебільшого шахрай... Потім вони" (singular, then plural), which is a minor slip. "Любовні шахраї виманили" in the headline is slightly loose. The source says 85 people reported losing money "so far this year", and the post says "втратили", which drops the fact that these are reported cases. Glossary: the RCMP is not given as «Канадська королівська кінна поліція (RCMP)» on first mention. The post only says "поліція RCMP", which is a glossary error. The «Canadian Anti-Fraud Centre» in brackets is an unneeded English name, and it isn't clear whether it should be given in Ukrainian. Language: mostly natural, but "зважати", "вигідне вкладення грошей" and "підмінюють обличчя" sound a little translated. The sentence "Підроблені обличчя й голос виглядають переконливо..." repeats the previous one. Story: the lede is a number, which is good. The post ends with advice, which is acceptable, but it has no clear "what's next" and the explanation is somewhat repetitive. The headline is one fact and natural, but "виманили" and "Любовні шахраї" are somewhat colloquial, and it doesn't mention deepfakes or the fact that the figures are reports to police.

### statcan-population

**Населення Канади у третьому кварталі зросло найповільніше з 2020 року**

За третій квартал населення Канади зросло на 0,2 %. Так повільно за цей період воно не росло з 2020 року. Про це в середу повідомило Статистичне управління Канади (Statistics Canada). Станом на 1 жовтня в країні жили 41,7 млн людей.

Зростання майже повністю забезпечили нові постійні резиденти. Тимчасових резидентів, зокрема іноземних студентів і працівників, стало на 65 тисяч менше.

Це сталося після рішень Оттави за останні два роки. Уряд обмежив кількість дозволів на навчання і змінив програми тимчасової праці. Федеральна влада хоче, щоб тимчасові резиденти становили меншу частку населення.

Економісти кажуть, що повільніше зростання послабить тиск на оренду житла у великих містах. Водночас у медицині та будівництві працівників може бракувати ще більше.

Серед провінцій найшвидше зросла Альберта — на 0,5 %. В Онтаріо та Британській Колумбії приріст був меншим за 0,1 %.

Judge: Facts match the source. Minor issues: (1) "нові постійні резиденти" doesn't use the glossary form (постійне резидентство (PR)), so a reviewer may flag it. (2) "Так повільно за цей період воно не росло з 2020 року" is slightly clumsy and could read as ambiguous. (3) The post is a straight retelling with no angle for Ukrainians in Canada, such as students, workers or renters. It gives no explanation of what the change means for them. (4) It ends on provincial figures, not on what comes next. The source gives nothing on that, but the ending feels like a list. (5) The headline is natural and has one fact, but it is abstract and has no human angle. (6) "Це сталося після рішень Оттави" is fine, but the order could be tighter.

### akwesasne-policing

**Поліція могавків Аквесасне спільно з поліцією Онтаріо патрулюватиме річку й траси**

Рада могавків Аквесасне та Провінційна поліція Онтаріо (OPP) підписали п'ятирічну угоду на 12 млн доларів. Про це в понеділок повідомила рада.

Поліціянти Аквесасне й OPP разом патрулюватимуть річку та траси поблизу громади, яка розташована на межі Онтаріо, Квебеку та штату Нью-Йорк.

За ці гроші також збудують новий відділок поліції на острові Корнуолл і навчать вісьмох нових поліцейських.

Велика вождиня Лора Бенедикт каже, що угода визнає: на виклики в громаді першою приїжджає саме поліція могавків. «Наші поліцейські знають ці води й ці родини. Тепер вони мають усе потрібне, щоб робити свою справу», — сказала вона.

В OPP повідомили, що спільні патрулі насамперед боротимуться з контрабандою, а влітку ще й дбатимуть про безпеку на воді.

Judge: Accuracy: mostly faithful. Minor slips: "Поліція Онтаріо" in the headline is imprecise (the source says OPP, a provincial police force; glossary name is Провінційна поліція Онтаріо). "Велика вождиня" is an acceptable rendering of Grand Chief. The quote "Тепер вони мають усе потрібне" slightly rephrases "This gives them the resources", which is acceptable. The addition "на виклики першою приїжджає" paraphrases "first responders" with a small interpretive shift. The "Поліціянти Аквесасне" wording is fine. Language: reads naturally; "Рада могавків Аквесасне" is a bit ambiguous (it should be Mohawk Council of Akwesasne), and "дбатимуть про безпеку на воді" is fine. Headline: one fact and natural, but uses a short form of the OPP name and omits the money, the concrete number. Usefulness and story: a faithful retelling, but the lede is generic, with no number or concrete change up front (the $12 million and five years come only in the second paragraph). There is no explanation of why it matters to Ukrainians in Canada, and there is no "what next" ending (the post ends on the OPP's focus). The structure is a plain retelling of the article.

### whole-story

**Близько 300 українців у Вінніпезі втратять вечірні курси англійської**

Центр Prairie Welcome Centre у Вінніпезі, який допомагає новоприбулим, з 31 березня припиняє вечірні курси англійської. Федеральні кошти тепер розподіляють інакше, і цього року центр отримав грант на 18 відсотків менший. Денні курси та семінари з пошуку роботи триватимуть, як і раніше.

На вечірні заняття ходили переважно ті, хто вдень працює. Директорка центру Лена Гарт каже, що саме вони постраждають найбільше:

«Це студенти, які мають дві роботи і дітей удома. Саме їх ми й втратимо».

Торік центр допоміг близько 2400 новоприбулим. Приблизно 1100 із них приїхали з України за програмою CUAET, і близько 300 із цих людей ходять на вечірні курси.

Студенти можуть перейти на онлайн-курс, який веде провінція. Записатися на нього можна буде з 3 березня, а заняття почнуться 7 квітня. Інший варіант — стати в чергу на денні курси.

Judge: Facts, numbers and dates match the source, and the CUAET glossary term is used correctly. Minor issues: (1) The headline stresses 300 Ukrainians, but the cut hits all evening students, not only Ukrainians. The post does not say how many students in total attend evening classes, because the source doesn't say. (2) The opening paragraph packs three facts together (the end date, the funding change and the continuing daytime classes), so it is a bit heavy. (3) The lede starts with the agency, not the people affected. (4) Some phrasing is slightly stiff: «Федеральні кошти тепер розподіляють інакше», «стати в чергу на денні курси». (5) It does not say who to contact to join the daytime waiting list, but the source gives no contact either, so nothing is invented.

