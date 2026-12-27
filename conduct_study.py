"""Biblical conduct, practical applications and respectful research (English/Russian)."""
import json
import streamlit as st


BOOKS={
    "Genesis":(1,"Бытие"), "Leviticus":(3,"Левит"), "Numbers":(4,"Числа"), "Deuteronomy":(5,"Второзаконие"),
    "Judges":(7,"Судей"), "Ruth":(8,"Руфь"), "1 Samuel":(9,"1 Самуила"), "Proverbs":(20,"Притчи"),
    "Matthew":(40,"Матфея"), "Mark":(41,"Марка"), "Luke":(42,"Луки"), "John":(43,"Иоанна"), "Acts":(44,"Деяния"),
    "Romans":(45,"Римлянам"), "1 Corinthians":(46,"1 Коринфянам"), "2 Corinthians":(47,"2 Коринфянам"),
    "Galatians":(48,"Галатам"), "Ephesians":(49,"Эфесянам"), "Philippians":(50,"Филиппийцам"),
    "Colossians":(51,"Колоссянам"), "1 Thessalonians":(52,"1 Фессалоникийцам"),
    "1 Timothy":(54,"1 Тимофею"), "2 Timothy":(55,"2 Тимофею"), "Titus":(56,"Титу"),
    "Hebrews":(58,"Евреям"), "James":(59,"Иакова"), "1 Peter":(60,"1 Петра"), "Revelation":(66,"Откровение"),
}
SECTIONS=[
    ("Neutrality and peaceful conduct","Нейтралитет и мирное поведение"),
    ("Delilah — greed versus loyalty","Далида — жадность или верность"),
    ("Dignity and respectful counsel","Достоинство и уважительное наставление"),
    ("Evidence and sound reasoning","Доказательства и здравые рассуждения"),
    ("Respectful dress and grooming","Опрятная одежда и внешний вид"),
    ("Respectable men, women and children","Достойные уважения мужчины, женщины и дети"),
    ("Sexual morality, the body and self-control","Половая нравственность, тело и самообладание"),
]
# Each entry contains an untranslated ID, section, bilingual title, scriptural references,
# original-context summary and separately labeled application. No numeric moral scores.
RECORDS={
    "king":(0,("Loyalty to God’s Kingdom","Верность Царству Бога"),[("John",6,"15"),("John",17,"14–16"),("John",18,"36")],
        ("Jesus withdrew when people sought to make him king; he described his kingdom as separate from the world.",
         "Иисус удалился, когда люди хотели сделать его царём; он объяснил, что его Царство не принадлежит этому миру."),
        ("Witnesses abstain from partisan politics and warfare as a matter of religious conscience, not hostility toward any nation.",
         "Свидетели Иеговы не участвуют в партийной политике и войнах по религиозным убеждениям, а не из враждебности к какой-либо стране.")),
    "civil":(0,("Respect civil authority","Уважение к властям"),[("Romans",13,"1–7"),("Mark",12,"13–17"),("1 Timothy",2,"1–2")],
        ("Paul urges subjection to governing authorities and prayer for those in authority; Jesus addresses the payment of taxes.",
         "Павел призывает подчиняться властям и молиться за тех, кто занимает высокое положение; Иисус говорит об уплате налогов."),
        ("Respect lawful civic duties, pay taxes and pursue peace. Religious neutrality does not mean refusing all cooperation with government.",
         "Уважайте законные гражданские обязанности, платите налоги и стремитесь к миру. Религиозный нейтралитет не означает отказ от любого сотрудничества с государством.")),
    "conscience":(0,("Conscience when duties conflict","Совесть при столкновении требований"),[("Acts",5,"29"),("1 Peter",3,"15–16")],
        ("The apostles place obedience to God first; Peter calls for a respectful defense of one’s hope.",
         "Апостолы ставят послушание Богу на первое место; Пётр призывает с уважением объяснять свою надежду."),
        ("Witnesses respectfully maintain religious convictions without coercing people who choose differently. This is a religious principle, not jurisdiction-specific legal advice.",
         "Свидетели Иеговы уважительно придерживаются своих религиозных убеждений, не принуждая тех, кто сделал другой выбор. Это религиозный принцип, а не юридическая консультация.")),
    "peace":(0,("Peace toward all people","Мир со всеми людьми"),[("Romans",12,"17–21"),("Matthew",5,"44"),("1 Peter",2,"17")],
        ("Christians are encouraged to avoid retaliation, love enemies and honor people.",
         "Христианам рекомендуется не мстить, любить врагов и уважать людей."),
        ("Peaceful conduct extends across national, political and cultural boundaries. Never equate ordinary citizens with a government’s actions.",
         "Мирное поведение не ограничивается национальными, политическими или культурными границами. Не отождествляйте обычных граждан с действиями их правительства.")),
    "offer":(1,("The offer of silver","Предложение серебра"),[("Judges",16,"4–5")],
        ("Philistine rulers offer Delilah 1,100 silver pieces each for discovering the source of Samson’s strength.",
         "Филистимские правители предлагают Далиде по 1100 серебряных монет за раскрытие источника силы Самсона."),
        ("The offered payment creates a conflict between financial gain and loyalty. The passage does not establish her nationality or every motive.",
         "Предложенная плата создаёт конфликт между материальной выгодой и верностью. Текст не устанавливает её национальность или все её мотивы.")),
    "pressure":(1,("Repeated pressure","Постоянное давление"),[("Judges",16,"6–17")],
        ("Delilah repeatedly demands Samson’s secret and uses emotional pressure until he discloses it.",
         "Далида снова и снова требует раскрыть тайну Самсона и давит на него, пока он не раскрывает её."),
        ("Do not manipulate affection, intensify pressure or exploit a person's trust for advantage. Respect boundaries.",
         "Не манипулируйте привязанностью, не усиливайте давление и не пользуйтесь чужим доверием ради выгоды. Уважайте личные границы.")),
    "betray":(1,("Trust betrayed","Предательство доверия"),[("Judges",16,"18–21")],
        ("After Samson tells Delilah about his Nazirite dedication, she summons the rulers; events lead to his capture.",
         "После того как Самсон рассказывает Далиде о своём назорействе, она зовёт правителей; события приводят к его пленению."),
        ("The narrative illustrates the consequences of betrayal. It is not grounds for judging women collectively, and does not excuse harm to another person.",
         "Рассказ показывает последствия предательства. Он не даёт основания осуждать всех женщин и не оправдывает причинение вреда другому человеку.")),
    "loyal":(1,("Loyalty as a contrast","Верность как противоположность"),[("Ruth",1,"16–17"),("1 Timothy",6,"9–10"),("Proverbs",11,"3")],
        ("Ruth chooses to stay with Naomi; Paul warns against the love of money; Proverbs commends integrity.",
         "Руфь решает остаться с Ноеминью; Павел предостерегает от любви к деньгам; Притчи хвалят честность."),
        ("Choose faithful, honest relationships over profit. Money itself is not the subject of condemnation; craving it at others’ expense is.",
         "Выбирайте верные и честные отношения, а не выгоду. Осуждаются не деньги сами по себе, а стремление к ним за счёт других.")),
    "listen":(2,("Listen before judging","Выслушать прежде, чем судить"),[("Proverbs",18,"13, 17"),("James",1,"19")],
        ("Proverbs warns against answering before hearing a matter and notes that a first account may be tested; James urges listening.",
         "Притчи предостерегают от ответа до выслушивания дела и напоминают, что первый рассказ можно проверить; Иаков призывает слушать."),
        ("Ask necessary questions sensitively, seek relevant facts and avoid premature conclusions. Do not equate asking for help with wrongdoing.",
         "Тактично задавайте необходимые вопросы, выясняйте факты и избегайте поспешных выводов. Просьба о помощи не является проступком.")),
    "gentle":(2,("Correct with mildness","Исправлять с мягкостью"),[("Galatians",6,"1"),("2 Timothy",2,"24–25")],
        ("Paul calls for gentle help to someone who has stumbled, and patience in instruction.",
         "Павел призывает мягко помогать оступившемуся человеку и проявлять терпение в наставлении."),
        ("Give specific, constructive Bible-based counsel without humiliation, insults, intimidation or unnecessary embarrassing questions.",
         "Давайте конкретный, созидательный совет на основе Библии без унижения, оскорблений, запугивания или ненужных неловких вопросов.")),
    "honor":(2,("Honor every age and gender","Уважать людей любого возраста и пола"),[("1 Timothy",5,"1–2"),("1 Peter",5,"2–3")],
        ("Timothy is directed to treat older and younger people with family-like respect; overseers are told not to dominate the flock.",
         "Тимофею велено относиться к пожилым и молодым с уважением как к семье; надзирателям нельзя господствовать над паствой."),
        ("Authority is a responsibility to care, not permission to bully or shame. Treat people impartially, including those not appointed to congregation roles.",
         "Власть — обязанность заботиться, а не разрешение запугивать или унижать. Относитесь ко всем беспристрастно, включая не имеющих назначений.")),
    "protect":(2,("Safety and responsible accountability","Безопасность и ответственное отношение"),[("Romans",13,"1–4"),("Proverbs",18,"13"),("James",2,"1–4")],
        ("The passages address civil authority, hearing facts and avoiding favoritism respectively.",
         "Эти отрывки соответственно касаются гражданской власти, выяснения фактов и отказа от лицеприятия."),
        ("Privacy and fairness must not prevent protection from harm or lawful reports to civil authorities. Witness publications distinguish congregation judicial rules from reporting alleged crimes; no second witness is needed to report suspected abuse.",
         "Конфиденциальность и справедливость не должны мешать защите от вреда или законным обращениям в компетентные органы. Публикации Свидетелей различают внутренние процедуры собрания и сообщения о предполагаемых преступлениях; для сообщения о подозрении в насилии второй свидетель не требуется.")),
    "claim":(3,("State the claim","Сформулировать утверждение"),[("Proverbs",18,"13"),("James",1,"19")],
        ("The passages emphasize listening before answering.",
         "Эти отрывки подчёркивают необходимость выслушать прежде, чем отвечать."),
        ("Write the exact claim, distinguish a question from an accusation, and identify what would count as evidence.",
         "Запишите точное утверждение, отличите вопрос от обвинения и определите, что могло бы служить доказательством.")),
    "source":(3,("Examine primary sources","Изучить первоисточники"),[("Acts",17,"11"),("2 Timothy",3,"16–17")],
        ("The Beroean listeners examine the Scriptures to evaluate what Paul taught.",
         "Верийцы исследуют Писания, чтобы проверить то, чему учил Павел."),
        ("Read the chapter, author, audience and original context. For historical claims also check original documents and independent scholarship.",
         "Изучите главу, автора, адресатов и первоначальный контекст. Для исторических утверждений также проверьте первичные документы и независимые исследования.")),
    "test":(3,("Test the interpretation","Проверить толкование"),[("Proverbs",18,"17"),("1 Thessalonians",5,"21")],
        ("Proverbs notes that an initial account can be questioned; Paul encourages testing what is heard.",
         "Притчи указывают, что первый рассказ можно проверить; Павел призывает испытывать услышанное."),
        ("Compare explanations, check translation differences and identify missing or contradictory evidence. An inference is not the same as an explicit textual fact.",
         "Сравните объяснения, проверьте различия переводов и выявите недостающие или противоречащие сведения. Вывод не равнозначен прямому факту текста.")),
    "revise":(3,("Conclude and revise humbly","Смиренно делать и пересматривать выводы"),[("Proverbs",18,"15"),("James",3,"17")],
        ("The wise seek knowledge; James describes wisdom as reasonable and peaceable.",
         "Мудрые ищут знания; Иаков описывает мудрость как разумную и мирную."),
        ("Label conclusions as established, interpretive or uncertain. Change a conclusion when stronger evidence requires it; present disagreement respectfully.",
         "Обозначайте выводы как установленные, основанные на толковании или неопределённые. Меняйте вывод при более убедительных доказательствах; выражайте несогласие уважительно.")),
    "modesty":(4,("Modest, clean, suitable dress","Скромная, чистая и уместная одежда"),[("1 Timothy",2,"9–10"),("1 Corinthians",10,"31"),("1 Samuel",16,"7")],
        ("Paul urges modest attire and reminds Christians to glorify God; Samuel’s account contrasts outward appearance with the heart.",
         "Павел призывает к скромной одежде и прославлению Бога; рассказ о Самуиле противопоставляет внешность сердцу."),
        ("Choose neat, suitable clothing according to setting and conscience. Principles apply to men and women; expensive clothing is not a spiritual qualification.",
         "Выбирайте опрятную и уместную одежду с учётом обстоятельств и совести. Принципы относятся к мужчинам и женщинам; дорогая одежда не является духовным требованием.")),
    "tattoo":(4,("Tattoos — law and principle","Татуировки — закон и принцип"),[("Leviticus",19,"28"),("Romans",10,"4"),("1 Timothy",2,"9–10")],
        ("Leviticus prohibits tattoo marks for ancient Israel. Paul describes Christ as the culmination of the Law and counsels modesty.",
         "Левит запрещает татуировки древнему Израилю. Павел говорит о завершении Закона во Христе и советует проявлять скромность."),
        ("Witness guidance considers motive, modesty, lasting consequences and respect for others, rather than applying the Mosaic prohibition as a Christian law. Do not condemn people for existing tattoos or prescribe unsafe removal.",
         "Рекомендации Свидетелей учитывают мотивы, скромность, длительные последствия и уважение к другим, а не применяют Моисеев запрет как христианский закон. Не осуждайте людей за уже имеющиеся татуировки и не советуйте опасное удаление.")),
    "samson_hair":(4,("Samson’s Nazirite hair","Волосы назорея Самсона"),[("Numbers",6,"1–5"),("Judges",13,"5"),("Judges",16,"17")],
        ("Uncut hair was a distinct sign of Nazirite dedication. Samson was designated a Nazirite from before birth.",
         "Нестриженые волосы были особым знаком назорейского посвящения. Самсон был назореем ещё до рождения."),
        ("Samson’s assignment is not a general instruction for Christian men's hairstyles. His strength came from God, not a magical quality of hair.",
         "Особое назначение Самсона не является общим указанием для причёсок христианских мужчин. Его сила исходила от Бога, а не от магических свойств волос.")),
    "mens_hair":(4,("Men’s hair in Paul’s day","Мужские волосы во времена Павла"),[("1 Corinthians",11,"14–15")],
        ("Paul contrasts men’s long hair with women’s long hair as part of his discussion of headship and worship.",
         "Павел противопоставляет длинные волосы мужчин длинным волосам женщин в обсуждении главенства и поклонения."),
        ("Witness grooming guidance favors neat, appropriately masculine styles, considering cultural context; Scripture gives no universal measurement of length. Samson’s special vow does not override this later counsel.",
         "Рекомендации Свидетелей по внешнему виду предпочитают опрятные, уместно мужские причёски с учётом культуры; Библия не задаёт универсальную длину. Особое назорейство Самсона не отменяет более поздний совет.")),
    "headcover":(4,("Head covering is situational","Головной убор зависит от ситуации"),[("1 Corinthians",11,"3–16")],
        ("Paul discusses prayer, prophesying and headship; his discussion does not instruct women to keep a covering on continually.",
         "Павел обсуждает молитву, пророчествование и главенство; он не требует, чтобы женщины постоянно носили головной убор."),
        ("Witness guidance calls for a covering in specified worship situations, such as conducting a Bible study in the presence of her husband or a baptized male Witness. Personal prayer and normal ministry without such a circumstance do not ordinarily require it. See the nine scenarios in the 1 Corinthians study.",
         "Рекомендации Свидетелей предусматривают головной убор в определённых ситуациях поклонения, например при проведении изучения Библии в присутствии мужа или крещёного брата. Личная молитва и обычное служение без таких обстоятельств обычно не требуют его. См. девять ситуаций в разделе 1 Коринфянам.")),
    "updates":(4,("Grooming refinements and judgment","Уточнения рекомендаций и отношение к другим"),[("Romans",14,"4"),("1 Corinthians",10,"31–33")],
        ("Paul cautions against judging another’s servant and urges consideration of others.",
         "Павел предостерегает от осуждения чужого слуги и призывает учитывать интересы других."),
        ("The 2023 Governing Body update addressed beards, and the March 2024 update addressed congregation attire. Review the original updates rather than treating older culture-specific guidance as permanent requirements.",
         "В обращении Руководящего совета за 2023 год обсуждалась борода, а в мартовском обращении за 2024 год — одежда на встречах. Обращайтесь к оригинальным сообщениям, не превращая прежние культурные рекомендации в постоянные правила.")),
    "overseer":(5,("Overseer — specific qualifications","Надзиратель — особые требования"),[("1 Timothy",3,"1–7"),("Titus",1,"5–9")],
        ("Paul lists qualifications for overseers: good reputation, marital faithfulness where applicable, hospitality, ability to teach, self-control, reasonable conduct, avoidance of violence and greed, and responsible care of the household.",
         "Павел перечисляет требования к надзирателям: хорошая репутация, супружеская верность, если женат, гостеприимство, умение учить, самообладание, благоразумие, отказ от насилия и жадности, ответственная забота о семье."),
        ("These are criteria for an appointed role, not a demand that every man hold that role or be married. Respectable conduct matters whether a man has an appointment or not.",
         "Это требования для назначенной обязанности, а не требование, чтобы каждый мужчина имел назначение или был женат. Достойное поведение важно независимо от назначения.")),
    "servant":(5,("Ministerial servants and dependability","Служебные помощники и надёжность"),[("1 Timothy",3,"8–13")],
        ("The letter requires seriousness, honest speech, restraint in drinking, freedom from dishonest gain, proven character and responsible family conduct.",
         "Письмо требует серьёзности, честной речи, умеренности в употреблении алкоголя, отсутствия нечестной наживы, проверенного характера и ответственности в семье."),
        ("Appointment is a responsibility, not an honorific or a measure of human worth. Qualities must be demonstrated in conduct.",
         "Назначение — ответственность, а не почётный титул или мера человеческой ценности. Качества должны проявляться в поведении.")),
    "man":(5,("Respectable Christian man","Достойный уважения христианин"),[("Titus",2,"2, 6–8"),("Ephesians",5,"25, 28–29"),("1 Peter",3,"7")],
        ("Titus counsels older and younger men about self-control and integrity; husbands are told to love and honor wives.",
         "Титу дан совет о самообладании и честности пожилых и молодых мужчин; мужьям велено любить и уважать жён."),
        ("Practice self-control, honest speech, gentleness and care. Family leadership is not coercion or entitlement; the counsel applies to actual relationships rather than a status contest.",
         "Проявляйте самообладание, честность, мягкость и заботу. Главенство в семье не означает принуждение или привилегию; совет относится к реальным отношениям, а не к соперничеству за статус.")),
    "woman":(5,("Respectable Christian woman","Достойная уважения христианка"),[("1 Timothy",3,"11"),("Titus",2,"3–5"),("Proverbs",31,"10–31")],
        ("Paul describes seriousness, avoidance of slander, moderation and faithfulness, and counsels older women to teach what is good. Proverbs praises a capable wife’s trustworthiness, initiative, generosity and reverence for God.",
         "Павел говорит о серьёзности, отказе от клеветы, умеренности и верности и советует пожилым женщинам учить добру. Притчи хвалят надёжность, инициативу, щедрость и почтение к Богу умелой жены."),
        ("These qualities matter in unmarried and married women. Proverbs 31 describes a wife, not a requirement for every woman to marry or perform identical tasks; the precise role of the women in 1 Timothy 3:11 is interpreted differently.",
         "Эти качества важны незамужним и замужним женщинам. Притчи 31 описывают жену, а не требуют от каждой женщины замужества или одинаковых обязанностей; точную роль женщин в 1 Тимофею 3:11 толкуют по-разному.")),
    "child":(5,("Children and young people","Дети и молодые люди"),[("Ephesians",6,"1–4"),("Colossians",3,"20–21"),("1 Timothy",4,"12")],
        ("Children are told to honor parents; parents are told not to provoke them. Paul encourages young Timothy to be an example in speech, conduct, love, faith and moral purity.",
         "Детям велено уважать родителей; родителям нельзя раздражать их. Павел призывает молодого Тимофея быть примером в речи, поведении, любви, вере и нравственной чистоте."),
        ("Encourage age-appropriate responsibility, honesty, kindness and faith. Children deserve safety and care; obedience never requires accepting abuse or remaining silent about it.",
         "Поощряйте соответствующую возрасту ответственность, честность, доброту и веру. Дети заслуживают безопасности и заботы; послушание не требует терпеть насилие или молчать о нём.")),
    "all":(5,("Shared qualities for everyone","Общие качества для всех"),[("Galatians",5,"22–23"),("1 Timothy",5,"1–2"),("Colossians",3,"12–14")],
        ("The letters encourage the fruitage of the spirit, family-like respect, compassion, humility, patience and love.",
         "Письма поощряют плод святого духа, уважение как в семье, сострадание, смирение, терпение и любовь."),
        ("There is no numeric score for a good person. All can cultivate Christian virtues, learn from mistakes and receive respectful care.",
         "Нельзя оценить доброту человека числом. Все могут развивать христианские качества, учиться на ошибках и получать уважительную заботу.")),
    "sexual":(6,("Flee sexual immorality — original context","Избегать половой безнравственности — исходный контекст"),[("1 Corinthians",6,"12–20"),("1 Thessalonians",4,"3–5"),("Hebrews",13,"4")],
        ("Paul’s discussion concerns sexual immorality and the Christian’s body, including the temple illustration. The NWT study note describes the collective spiritual temple, while verses 18–20 urge Christians to honor God with their bodies.",
         "Павел обсуждает половую безнравственность и тело христианина, включая сравнение с храмом. Примечание к «Переводу нового мира» объясняет общий духовный храм, а стихи 18–20 призывают прославлять Бога своим телом."),
        ("Witness teaching stresses sexual faithfulness and moral self-control. Consent and dignity matter; never blame a victim for assault. This passage does not mention tobacco or modern substances.",
         "Учение Свидетелей подчёркивает половую верность и нравственное самообладание. Согласие и достоинство важны; нельзя обвинять жертву насилия. В этом отрывке нет упоминания табака или современных веществ.")),
    "faithfulness":(6,("Faithfulness and moral habits","Верность и нравственные привычки"),[("1 Corinthians",6,"9–11"),("Matthew",5,"27–28"),("Colossians",3,"5"),("Hebrews",13,"4")],
        ("Paul urges Christians to abandon sexually immoral practices and improper desires; Jesus addresses adultery of the heart and Hebrews honors marriage.",
         "Павел призывает христиан оставить безнравственные половые поступки и неправильные желания; Иисус говорит о прелюбодеянии в сердце, а Евреям — об уважении к браку."),
        ("Witnesses teach sexual relations within marriage and abstention from adultery, premarital sex and pornography. Cultivate self-control, honesty and respect, and offer compassionate support for positive change rather than humiliation.",
         "Свидетели учат, что половые отношения уместны в браке, и призывают избегать прелюбодеяния, добрачных половых отношений и порнографии. Развивайте самообладание, честность и уважение, поддерживая положительные изменения без унижения.")),
    "temple":(6,("Temple imagery and holiness","Образ храма и святость"),[("1 Corinthians",3,"16–17"),("1 Corinthians",6,"19–20"),("Romans",12,"1"),("2 Corinthians",7,"1")],
        ("Paul uses temple imagery for God’s people and urges dedication of the body and cleansing from defilement.",
         "Павел использует образ храма применительно к народу Бога и призывает посвящать тело Богу и очищаться от осквернения."),
        ("Respect the original context before applying a wider principle of caring for the body, moral purity and respect for life.",
         "Учитывайте исходный контекст, прежде чем применять более широкий принцип заботы о теле, нравственной чистоты и уважения к жизни.")),
    "smoking":(6,("Smoking — related principles","Курение — связанные принципы"),[("2 Corinthians",7,"1"),("Acts",17,"24–25"),("Matthew",22,"39")],
        ("The Bible does not mention tobacco; these passages discuss purity, life as a gift and love of neighbor.",
         "Библия не упоминает табак; эти отрывки говорят о чистоте, жизни как даре и любви к ближнему."),
        ("Witnesses apply these principles to avoiding tobacco use and protecting others from smoke. Offer compassionate support for quitting without shaming people who struggle with addiction.",
         "Свидетели применяют эти принципы к отказу от табака и защите других от дыма. Предлагайте сочувственную помощь желающим бросить курить, не стыдя тех, кто борется с зависимостью.")),
    "wine":(6,("Alcohol — moderation and choice","Алкоголь — умеренность и выбор"),[("John",2,"1–10"),("Ephesians",5,"18"),("1 Timothy",3,"3, 8")],
        ("The Bible describes wine in ordinary settings, while explicitly warning against drunkenness and excessive drinking.",
         "Библия описывает вино в обычных обстоятельствах и прямо предостерегает от пьянства и чрезмерного употребления."),
        ("Witness guidance distinguishes moderate drinking from overdrinking and supports choosing not to drink. Do not pressure someone to consume alcohol.",
         "Рекомендации Свидетелей различают умеренное и чрезмерное употребление алкоголя и поддерживают выбор вообще не пить. Не принуждайте человека употреблять алкоголь.")),
    "snake":(6,("Overdrinking bites like a serpent","Чрезмерное питьё жалит как змея"),[("Proverbs",23,"29–35"),("Luke",21,"34")],
        ("The proverb moves from wine's appealing appearance to a serpent’s bite, disorientation, injury and a renewed desire to drink. Jesus warns against heavy drinking.",
         "Притча переходит от привлекательного вида вина к укусу змеи, дезориентации, травмам и новому желанию выпить. Иисус предостерегает от чрезмерного питья."),
        ("The serpent is a literary illustration of deceptive appeal and painful consequences, not a literal description or blood-alcohol measurement. Seek appropriate support for harmful drinking.",
         "Змея — образ обманчивой привлекательности и болезненных последствий, а не буквальное описание или показатель алкоголя в крови. При вредном употреблении обращайтесь за подходящей помощью.")),
}
BOOK_SECTIONS={
    "Judges":1,"Ruth":1,"Proverbs":3,"Acts":3,"John":0,"Mark":0,"Romans":0,"Galatians":2,
    "James":2,"1 Peter":2,"1 Timothy":5,"2 Timothy":2,"Titus":5,"Ephesians":5,"Colossians":5,
    "1 Corinthians":4,"2 Corinthians":6,"Leviticus":4,"Numbers":4,"1 Thessalonians":6,
}
# Relationship paths are conceptual teaching summaries, not measures of virtue.
GRAPHS=[
    [("king","civil"),("king","conscience"),("civil","peace"),("conscience","peace")],
    [("offer","pressure"),("pressure","betray"),("offer","loyal")],
    [("listen","gentle"),("gentle","honor"),("listen","protect")],
    [("claim","source"),("source","test"),("test","revise"),("revise","claim")],
    [("modesty","tattoo"),("modesty","mens_hair"),("samson_hair","mens_hair"),("modesty","headcover"),("modesty","updates")],
    [("all","overseer"),("all","servant"),("all","man"),("all","woman"),("all","child")],
    [("temple","sexual"),("sexual","faithfulness"),("temple","smoking"),("temple","wine"),("wine","snake")],
]
RUSSIA=[
    ("20 Apr 2017","20 апреля 2017",("Russian Supreme Court dissolution decision","Решение Верховного суда РФ о ликвидации"),
     ("The court ordered the dissolution of the Administrative Center and affiliated local legal entities under extremism legislation.",
      "Суд постановил ликвидировать Управленческий центр и связанные местные юридические лица на основании законодательства об экстремизме.")),
    ("17 Jul 2017","17 июля 2017",("Appeal dismissed","Апелляция отклонена"),
     ("The appellate chamber of the Supreme Court upheld the decision.",
      "Апелляционная коллегия Верховного суда оставила решение в силе.")),
    ("7 Jun 2022","7 июня 2022",("European Court of Human Rights judgment","Решение Европейского суда по правам человека"),
     ("In Taganrog LRO and Others v. Russia the court found multiple Convention violations concerning, among other matters, the dissolution and prosecution of Witness organizations and believers.",
      "В деле «Таганрогская местная религиозная организация и другие против России» суд установил ряд нарушений Конвенции, в частности связанных с ликвидацией организаций и преследованием верующих.")),
]
ECHR="https://hudoc.echr.coe.int/?i=001-217535"
NEUTRAL="https://www.jw.org/en/jehovahs-witnesses/faq/political-neutrality/"
NEUTRAL_RU="https://www.jw.org/ru/свидетели-иеговы/часто-задаваемые-вопросы/политический-нейтралитет/"
RUS_JW="https://www.jw.org/en/news/region/russia/supreme-court-rules-to-criminalize-jehovahs-witnesses-activity/"
RUS_JW_RU="https://www.jw.org/ru/новости/регионы/россия/верховный-суд-решение-против-свидетелей/"
SOURCES=[
    [(("Neutrality FAQ","Политический нейтралитет"),NEUTRAL,NEUTRAL_RU),
     (("What It Means to Be Neutral","Что значит сохранять нейтралитет (англ.)"),"https://www.jw.org/en/library/books/enjoy-life-forever/section-3/lesson-45/",None)],
    [(("Samson Triumphs in the Strength of Jehovah","Самсон побеждает силой Иеговы (англ.)"),"https://wol.jw.org/en/wol/d/r1/lp-e/2005206",None)],
    [(("Do You Respect Their Dignity?","Уважаете ли вы достоинство других?"),"https://wol.jw.org/en/wol/d/r1/lp-e/1998247","https://wol.jw.org/ru/wol/d/r2/lp-u/1998247"),
     (("Love and Justice in the Face of Wickedness","Любовь и справедливость перед лицом зла (англ.)"),"https://www.jw.org/en/library/magazines/watchtower-study-may-2019/love-justice-face-of-wickedness/",None)],
    [(("Acts 17 study notes","Примечания к Деяниям 17 (англ.)"),"https://wol.jw.org/en/wol/d/r1/lp-e/1001070706",None)],
    [(("Why Our Clothing and Appearance Matter","Почему важен внешний вид (англ.)"),"https://www.jw.org/en/library/books/enjoy-life-forever/section-4/lesson-52/",None),
     (("What Does the Bible Say About Tattoos?","Что Библия говорит о татуировках? (англ.)"),"https://www.jw.org/en/bible-teachings/questions/bible-say-about-tattoos/",None),
     (("Head Coverings — When and Why?","Головные уборы — когда и почему? (англ.)"),"https://www.jw.org/en/library/books/gods-love/christian-woman-head-covering/",None),
     (("2023 Governing Body Update #8","Новости Руководящего совета 2023, № 8 (англ.)"),"https://www.jw.org/en/news/region/global/2023-Governing-Body-Update-8/",None),
     (("2024 Governing Body Update #2","Новости Руководящего совета 2024, № 2 (англ.)"),"https://www.jw.org/en/news/region/global/2024-Governing-Body-Update-2/",None)],
    [(("1 Timothy 3 — Study Bible","1 Тимофею 3"),"https://www.jw.org/en/library/bible/study-bible/books/1-timothy/3/","https://wol.jw.org/ru/wol/b/r2/lp-u/nwt/54/3"),
     (("Proverbs 31 — capable wife","Притчи 31 — умеющая жена (англ.)"),"https://www.jw.org/en/library/jw-meeting-workbook/november-2016-mwb/meeting-schedule-nov7-13/the-bible-describes-a-capable-wife/",None)],
    [(("What Does the Bible Say About Sex?","Что Библия говорит о сексе? (англ.)"),"https://www.jw.org/en/library/books/enjoy-life-forever/section-3/lesson-41/",None),
     (("What Does the Bible Say About Pornography?","Что Библия говорит о порнографии? (англ.)"),"https://www.jw.org/en/bible-teachings/questions/what-does-the-bible-say-about-pornography/",None),
     (("1 Corinthians 6:19 — study note","1 Коринфянам 6:19 — примечание (англ.)"),"https://wol.jw.org/en/wol/dx/r1/lp-e/1001070150/28578",None),
     (("Is Smoking a Sin?","Грех ли курить? (англ.)"),"https://www.jw.org/en/bible-teachings/questions/smoking-sin/",None),
     (("What Does the Bible Say About Alcohol?","Что Библия говорит об алкоголе? (англ.)"),"https://www.jw.org/en/bible-teachings/questions/is-drinking-a-sin/",None)],
]
SNAKE_STEPS=[
    ("Appealing appearance","Привлекательный вид"),
    ("Serpent’s bite","Укус змеи"),
    ("Pain and disorientation","Боль и дезориентация"),
    ("Desire to drink again","Желание выпить снова"),
]

def ref_text(p,lang):
    book,ch,vs=p
    return f"{BOOKS[book][1] if lang else book} {ch}:{vs}"

def bible_url(p,lang):
    book,ch,_=p
    base="https://wol.jw.org/ru/wol/b/r2/lp-u/nwt/" if lang else "https://wol.jw.org/en/wol/b/r1/lp-e/nwtsty/"
    return base+f"{BOOKS[book][0]}/{ch}"

def graph(section,selected,lang):
    lines=['digraph { rankdir=TB; bgcolor="transparent"; node [shape=box,style="rounded,filled",fontcolor="#17324a",color="#667f8d",margin="0.12"]; edge [color="#6a879a"];']
    for id,(s,title,refs,_,_) in RECORDS.items():
        if s!=section:continue
        label=title[lang]+"\n"+ref_text(refs[0],lang)
        lines.append(f'{id} [label={json.dumps(label,ensure_ascii=False)},fillcolor="{ "#ffe1a0" if id==selected else "#e7eff6"}"];')
    for a,b in GRAPHS[section]:
        # The loyalty alternative, distinct contexts and shared virtues are comparisons, not causes.
        style="dashed" if b=="loyal" or section in (4,5,6) else "solid"
        lines.append(f'{a} -> {b} [style={style}];')
    return "\n".join(lines)+"\n}"

def serpent_graph(lang):
    lines=['digraph { rankdir=TB; bgcolor="transparent"; node [shape=box,style="rounded,filled",color="#845f46",fontcolor="#302a25"]; edge [color="#9d795e"];']
    for i,pair in enumerate(SNAKE_STEPS):
        color=("#f8e0a0","#f6c9a5","#f2cdcb","#e7d7ca")[i]
        lines.append(f'n{i} [label={json.dumps(pair[lang],ensure_ascii=False)},fillcolor="{color}"];')
    lines.append("n0->n1->n2->n3; n3->n0 [style=dashed]; }")
    return "\n".join(lines)

def russia_panel(key,lang):
    def loc(en,ru):return ru if lang else en
    st.markdown("#### "+loc("Russia — historical neutrality and religious freedom context","Россия — исторический контекст нейтралитета и свободы вероисповедания"))
    st.caption(loc("Documented legal events, not a claim that the ban was caused solely by neutrality. Distinguish state decisions from ordinary citizens.",
                   "Документированные юридические события, а не утверждение, что запрет был вызван исключительно нейтралитетом. Отличайте решения государства от обычных граждан."))
    i=st.selectbox(loc("Explore a dated event","Выберите событие"),list(range(len(RUSSIA))),key=f"{key}_russia",
                   format_func=lambda i:f"{RUSSIA[i][lang]} — {RUSSIA[i][2][lang]}")
    st.markdown("**"+RUSSIA[i][2][lang]+"**")
    st.write(RUSSIA[i][3][lang])
    st.link_button(loc("Court judgment — primary record (English)","Решение ЕСПЧ — первоисточник (англ.)"),ECHR)
    st.link_button(loc("Witness report of the 2017 decision","Сообщение Свидетелей о решении 2017 года"),RUS_JW_RU if lang else RUS_JW)
    st.caption(loc("This is a historical timeline, not a live legal-status tracker or advice about local law.",
                   "Это историческая хронология, а не мониторинг действующего права или юридическая консультация."))

def conduct_study(key,*,initial=0):
    locale=st.query_params.get("lang",st.session_state.get("ns_network_language","en"))
    preferred=int(locale=="ru")
    lang=int(st.radio("Study language / Язык изучения",["English","Русский"],index=preferred,
                      horizontal=True,key=f"{key}_conduct_lang_{preferred}")=="Русский")
    def loc(en,ru):return ru if lang else en
    st.subheader(loc("Christian conduct — Scripture and practical application","Христианское поведение — Писание и практическое применение"))
    st.caption(loc("Biblical context, Witness interpretation and suggested applications are separated. These charts are study aids, not judgments of individual worth.",
                   "Библейский контекст, понимание Свидетелей и предложенное применение разделены. Это учебные схемы, а не оценка ценности человека."))
    section=st.selectbox(loc("Choose a conduct topic","Выберите тему"),list(range(len(SECTIONS))),index=initial,
                         format_func=lambda i:SECTIONS[i][lang],key=f"{key}_conduct_section")
    options=[id for id,r in RECORDS.items() if r[0]==section]
    record_key=f"{key}_conduct_record"
    if record_key in st.session_state and st.session_state[record_key] not in options:
        st.session_state[record_key]=options[0]
    selected=st.selectbox(loc("Explore a Scripture connection","Выберите связь с Писанием"),options,
                          key=record_key,format_func=lambda id:RECORDS[id][1][lang])
    st.graphviz_chart(graph(section,selected,lang))
    st.caption(loc("Gold highlights your selection. Dashed arrows mark thematic comparisons rather than causal relationships.",
                   "Золотой цвет выделяет выбранный пункт. Пунктир показывает тематические сравнения, а не причинные связи."))
    _,title,refs,context,application=RECORDS[selected]
    st.markdown("**"+title[lang]+"**")
    st.markdown("**"+loc("Biblical context","Библейский контекст")+"**")
    st.write(context[lang])
    st.markdown("**"+loc("Practical application / Witness understanding","Практическое применение / понимание Свидетелей")+"**")
    st.write(application[lang])
    for p in refs:
        st.link_button(ref_text(p,lang),bible_url(p,lang))
    if section==0:
        russia_panel(key,lang)
    if section==6 and selected=="snake":
        st.markdown("#### "+loc("Proverbs 23:29–35 — the serpent illustration","Притчи 23:29–35 — образ змеи"))
        st.graphviz_chart(serpent_graph(lang))
        st.caption(loc("A conceptual illustration of the proverb, not a clinical diagnostic tool.","Наглядное объяснение притчи, а не медицинский диагностический инструмент."))
    with st.expander(loc("Study sources","Источники для изучения")):
        for label,en_url,ru_url in SOURCES[section]:
            st.link_button(label[lang],ru_url if lang and ru_url else en_url)
