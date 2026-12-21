# Every translation of the app, one block per language, in the same order as FR.   python tools/translations.py
# writes lang/<code>.json ({French text: translation}) and stops if a line is missing or the page has a text not listed here.
# These translations help the PARENT: the child always hears French. Have each language read by a native speaker.
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
key = lambda t: re.sub(r"\s*!$", "", t)      # "Assieds-toi !" and "Assieds-toi" share one translation

# lines: je dis / copains / la maîtresse dit / en classe / mon école / couleurs / nombres / bouge / missions / conseils / catégories / réglages / appareil / histoire
FR = """
Bonjour|Au revoir|Merci|S'il te plaît|Oui|Non|Je peux aller aux toilettes ?|J'ai faim|J'ai soif|J'ai mal|Il m'a fait mal|Aide-moi, s'il te plaît|Je ne comprends pas|J'ai fini|Je suis fatigué|J'ai froid|Je veux ma maman|C'est à moi|Je peux jouer ?|Pardon
Tu veux jouer avec moi ?|Comment tu t'appelles ?|À mon tour|Attends-moi|Moi aussi|Encore|C'est quoi ?|Je ne veux pas|Je suis content|Je suis triste|J'ai chaud|Je suis tombé|Où est papa ?
Écoute|Regarde|Chut|Assieds-toi|Lève-toi|Viens ici|Mets-toi en rang|Donne la main|On range|Lave-toi les mains|Mets ton manteau|Attends ton tour|Lève le doigt|Attention|Doucement|Arrête|C'est l'heure de manger|C'est l'heure de la sieste|C'est la récréation|Bravo
Ça va ?|On chante|On dessine|Ferme les yeux|Partage avec les copains|On ne tape pas|Mets tes chaussons|Bois de l'eau|Dis merci|Maman va venir|Mouche ton nez|Finis ton assiette
la maîtresse|l'ATSEM|les copains|le doudou|le cartable|l'école|le goûter|le crayon|le livre|les chaussures|la cour|le toboggan|la cantine|le ballon|les jouets|la chaise|les ciseaux
rouge|bleu|jaune|vert|orange|rose|noir|blanc
un|deux|trois|quatre|cinq|six|sept|huit
Lève les bras|Tape dans tes mains|Saute|Tourne|Marche|Cours|Accroupis-toi|Danse|Montre ton nez|Fais comme moi|Vole comme un oiseau|Tape des pieds|Touche tes pieds|Lève une jambe
Va dire bonjour à quelqu'un|Demande de l'eau|Dis merci à quelqu'un|Joue avec quelqu'un|Fais ton plus beau sourire|Va te laver les mains|Range un jouet|Va chercher ton manteau|Chante une chanson|Fais un dessin|Va chercher ton doudou|Montre tes chaussures|Regarde un livre avec quelqu'un|Trouve quelque chose de rouge|Trouve quelque chose de bleu|Compte tes doigts|Danse avec quelqu'un|Saute trois fois
Allez-y ensemble.|Attendez qu'il dise « J'ai soif ».|Donnez-lui un petit objet.|Faites rouler un ballon, chacun son tour.|Puis faites une tête triste.|Nommez l'eau, le savon, la serviette.|Rangez avec lui.|Laissez-le le mettre tout seul.|Dans la langue que vous voulez.|Demandez-lui : « C'est quoi ? »|Dites bonjour au doudou.|De quelle couleur sont-elles ?|Parlez des images, sans lire.|Cherchez ensemble.|Comptez avec lui, à voix haute.|Mettez votre musique préférée.|Comptez : un, deux, trois !
Je dis|Copains|Maîtresse|En classe|L'école|Grand jeu|Couleurs|Je compte|Bouge
Réglages|Traduction|Vitesse de la voix|Lente|Normale|Images par question|Mot écrit|Durée|Sans limite|Avec un adulte :|Adulte : appuyez 2 secondes pour continuer|Le guide|Plein écran|Cinq minutes par jour, avec un adulte.|À bientôt
Tu joues sur quoi ?|Téléphone|Ordinateur|Appareil
Histoire|Bonjour maîtresse|J'enlève mon manteau|Maman est là|Au revoir maîtresse|Fais coucou|Enlève ton manteau|Fais-toi un gros câlin|Attrape le ballon|Range les jouets|Fais un bisou|Joue à l'école avec quelqu'un|Vous faites la maîtresse.
"""

T = {}
T["ar"] = """
مرحبا|إلى اللقاء|شكرًا|من فضلك|نعم|لا|هل يمكنني الذهاب إلى الحمّام؟|أنا جائع|أنا عطشان|أشعر بألم|لقد آذاني|ساعدني من فضلك|لا أفهم|انتهيت|أنا متعب|أشعر بالبرد|أريد أمي|هذا لي|هل يمكنني أن ألعب؟|آسف
هل تريد أن تلعب معي؟|ما اسمك؟|دوري|انتظرني|أنا أيضًا|مرة أخرى|ما هذا؟|لا أريد|أنا سعيد|أنا حزين|أشعر بالحرّ|لقد وقعت|أين بابا؟
استمع|انظر|هس|اجلس|قف|تعال هنا|قف في الصف|أعطني يدك|هيا نرتّب|اغسل يديك|البس معطفك|انتظر دورك|ارفع إصبعك|انتبه|بهدوء|توقف|حان وقت الأكل|حان وقت القيلولة|حان وقت الاستراحة|أحسنت
كيف حالك؟|هيا نغنّي|هيا نرسم|أغمض عينيك|شارك مع أصدقائك|لا نضرب|البس خفّيك|اشرب الماء|قل شكرًا|ماما ستأتي|امسح أنفك|أكمل طبقك
المعلّمة|مساعدة المعلّمة|الأصدقاء|الدمية المفضّلة|الحقيبة المدرسية|المدرسة|الوجبة الخفيفة|القلم|الكتاب|الحذاء|ساحة المدرسة|الزحليقة|مطعم المدرسة|الكرة|الألعاب|الكرسي|المقص
أحمر|أزرق|أصفر|أخضر|برتقالي|وردي|أسود|أبيض
واحد|اثنان|ثلاثة|أربعة|خمسة|ستة|سبعة|ثمانية
ارفع ذراعيك|صفّق بيديك|اقفز|دُر|امشِ|اركض|اجلس القرفصاء|ارقص|أشر إلى أنفك|افعل مثلي|طِر مثل العصفور|اضرب الأرض بقدميك|المس قدميك|ارفع ساقًا واحدة
اذهب وقل مرحبا لأحد|اطلب الماء|قل شكرًا لأحد|العب مع أحد|ابتسم أجمل ابتسامة|اذهب واغسل يديك|رتّب لعبة|أحضر معطفك|غنِّ أغنية|ارسم رسمة|أحضر دميتك المفضّلة|أرِنا حذاءك|تصفّح كتابًا مع أحد|ابحث عن شيء أحمر|ابحث عن شيء أزرق|عُدّ أصابعك|ارقص مع أحد|اقفز ثلاث مرات
اذهبا معًا.|انتظروا حتى يقول « J'ai soif ».|أعطوه شيئًا صغيرًا.|دحرجوا كرة، كلٌّ بدوره.|ثم اصنعوا وجهًا حزينًا.|سمّوا الماء والصابون والمنشفة.|رتّبوا معه.|دعوه يلبسه بمفرده.|باللغة التي تريدونها.|اسألوه: « C'est quoi ? »|قولوا مرحبا للدمية.|ما لونه؟|تحدّثوا عن الصور دون قراءة.|ابحثوا معًا.|عُدّوا معه بصوت عالٍ.|شغّلوا موسيقاكم المفضّلة.|عُدّوا: un, deux, trois !
أنا أقول|الأصدقاء|المعلّمة|في الصف|المدرسة|اللعبة الكبرى|الألوان|أنا أعدّ|تحرّك
الإعدادات|الترجمة|سرعة الصوت|بطيئة|عادية|عدد الصور في كل سؤال|الكلمة المكتوبة|المدة|بلا حدّ|مع شخص بالغ:|للبالغين: اضغط ثانيتين للمتابعة|الدليل|ملء الشاشة|خمس دقائق في اليوم، مع شخص بالغ.|إلى اللقاء قريبًا
على ماذا تلعب؟|هاتف|حاسوب|الجهاز
قصة|صباح الخير يا معلّمتي|أخلع معطفي|ماما هنا|مع السلامة يا معلّمتي|لوّح بيدك|اخلع معطفك|احضن نفسك بقوة|أمسك الكرة|رتّب الألعاب|أرسل قبلة|العب لعبة المدرسة مع أحد|أنتم تلعبون دور المعلّمة.
"""
T["tr"] = """
Merhaba|Hoşça kal|Teşekkürler|Lütfen|Evet|Hayır|Tuvalete gidebilir miyim?|Acıktım|Susadım|Canım acıyor|Canımı acıttı|Bana yardım et, lütfen|Anlamıyorum|Bitirdim|Yorgunum|Üşüyorum|Annemi istiyorum|Bu benim|Oynayabilir miyim?|Özür dilerim
Benimle oynamak ister misin?|Adın ne?|Sıra bende|Beni bekle|Ben de|Bir daha|Bu ne?|İstemiyorum|Mutluyum|Üzgünüm|Sıcakladım|Düştüm|Babam nerede?
Dinle|Bak|Şşş|Otur|Ayağa kalk|Buraya gel|Sıraya gir|Elini ver|Topluyoruz|Ellerini yıka|Montunu giy|Sıranı bekle|Parmağını kaldır|Dikkat|Yavaşça|Dur|Yemek zamanı|Uyku zamanı|Teneffüs zamanı|Aferin
İyi misin?|Şarkı söylüyoruz|Resim yapıyoruz|Gözlerini kapat|Arkadaşlarınla paylaş|Vurmak yok|Ev ayakkabılarını giy|Su iç|Teşekkür et|Annen gelecek|Burnunu sil|Tabağını bitir
öğretmen|öğretmen yardımcısı|arkadaşlar|uyku oyuncağı|okul çantası|okul|ikindi atıştırmalığı|kalem|kitap|ayakkabılar|okul bahçesi|kaydırak|yemekhane|top|oyuncaklar|sandalye|makas
kırmızı|mavi|sarı|yeşil|turuncu|pembe|siyah|beyaz
bir|iki|üç|dört|beş|altı|yedi|sekiz
Kollarını kaldır|Ellerini çırp|Zıpla|Dön|Yürü|Koş|Çömel|Dans et|Burnunu göster|Benim gibi yap|Kuş gibi uç|Ayaklarını yere vur|Ayaklarına dokun|Bir bacağını kaldır
Git birine merhaba de|Su iste|Birine teşekkür et|Biriyle oyna|En güzel gülüşünü göster|Git ellerini yıka|Bir oyuncağı topla|Git montunu getir|Bir şarkı söyle|Bir resim yap|Uyku oyuncağını getir|Ayakkabılarını göster|Biriyle bir kitaba bak|Kırmızı bir şey bul|Mavi bir şey bul|Parmaklarını say|Biriyle dans et|Üç kez zıpla
Birlikte gidin.|« J'ai soif » demesini bekleyin.|Ona küçük bir eşya verin.|Sırayla bir top yuvarlayın.|Sonra üzgün bir yüz yapın.|Suyu, sabunu, havluyu adlandırın.|Onunla birlikte toplayın.|Bırakın kendisi giysin.|İstediğiniz dilde.|Ona sorun: « C'est quoi ? »|Oyuncağa merhaba deyin.|Ne renkler?|Okumadan resimler hakkında konuşun.|Birlikte arayın.|Onunla yüksek sesle sayın.|En sevdiğiniz müziği açın.|Sayın: un, deux, trois !
Ben söylüyorum|Arkadaşlar|Öğretmen|Sınıfta|Okul|Büyük oyun|Renkler|Sayıyorum|Hareket et
Ayarlar|Çeviri|Ses hızı|Yavaş|Normal|Soru başına resim|Yazılı kelime|Süre|Sınırsız|Bir yetişkinle:|Yetişkin: devam etmek için 2 saniye basın|Rehber|Tam ekran|Günde beş dakika, bir yetişkinle.|Görüşürüz
Neyle oynuyorsun?|Telefon|Bilgisayar|Cihaz
Hikâye|Günaydın öğretmenim|Montumu çıkarıyorum|Annem geldi|Hoşça kal öğretmenim|El salla|Montunu çıkar|Kendine kocaman sarıl|Topu yakala|Oyuncakları topla|Bir öpücük gönder|Biriyle okulculuk oyna|Öğretmen siz olun.
"""
T["pt"] = """
Olá|Adeus|Obrigado|Por favor|Sim|Não|Posso ir à casa de banho?|Tenho fome|Tenho sede|Dói-me|Ele magoou-me|Ajuda-me, por favor|Não percebo|Já acabei|Estou cansado|Tenho frio|Quero a minha mãe|É meu|Posso brincar?|Desculpa
Queres brincar comigo?|Como te chamas?|É a minha vez|Espera por mim|Eu também|Mais uma vez|O que é isto?|Não quero|Estou contente|Estou triste|Tenho calor|Caí|Onde está o papá?
Ouve|Olha|Chiu|Senta-te|Levanta-te|Vem cá|Põe-te na fila|Dá a mão|Vamos arrumar|Lava as mãos|Veste o casaco|Espera pela tua vez|Levanta o dedo|Cuidado|Devagar|Para|São horas de comer|São horas da sesta|É hora do recreio|Muito bem
Estás bem?|Vamos cantar|Vamos desenhar|Fecha os olhos|Partilha com os amigos|Não se bate|Calça as pantufas|Bebe água|Diz obrigado|A mamã já vem|Assoa o nariz|Come tudo
a professora|a auxiliar|os amigos|o peluche preferido|a mochila|a escola|o lanche|o lápis|o livro|os sapatos|o recreio|o escorrega|a cantina|a bola|os brinquedos|a cadeira|a tesoura
vermelho|azul|amarelo|verde|laranja|cor-de-rosa|preto|branco
um|dois|três|quatro|cinco|seis|sete|oito
Levanta os braços|Bate palmas|Salta|Dá uma volta|Anda|Corre|Agacha-te|Dança|Mostra o nariz|Faz como eu|Voa como um pássaro|Bate os pés|Toca nos pés|Levanta uma perna
Vai dizer olá a alguém|Pede água|Diz obrigado a alguém|Brinca com alguém|Faz o teu melhor sorriso|Vai lavar as mãos|Arruma um brinquedo|Vai buscar o casaco|Canta uma canção|Faz um desenho|Vai buscar o teu peluche|Mostra os teus sapatos|Vê um livro com alguém|Encontra uma coisa vermelha|Encontra uma coisa azul|Conta os dedos|Dança com alguém|Salta três vezes
Vão juntos.|Espere que ele diga « J'ai soif ».|Dê-lhe um objeto pequeno.|Façam rolar uma bola, à vez.|Depois façam uma cara triste.|Diga o nome da água, do sabão, da toalha.|Arrume com ele.|Deixe-o vestir sozinho.|Na língua que quiserem.|Pergunte-lhe: « C'est quoi ? »|Digam olá ao peluche.|De que cor são?|Falem das imagens, sem ler.|Procurem juntos.|Conte com ele, em voz alta.|Ponham a vossa música preferida.|Contem: un, deux, trois !
Eu digo|Amigos|Professora|Na sala|A escola|Grande jogo|Cores|Eu conto|Mexe-te
Definições|Tradução|Velocidade da voz|Lenta|Normal|Imagens por pergunta|Palavra escrita|Duração|Sem limite|Com um adulto:|Adulto: prima 2 segundos para continuar|O guia|Ecrã inteiro|Cinco minutos por dia, com um adulto.|Até breve
Em que vais jogar?|Telemóvel|Computador|Aparelho
História|Bom dia, professora|Tiro o meu casaco|A mamã está aqui|Adeus, professora|Acena com a mão|Tira o casaco|Dá um grande abraço a ti próprio|Apanha a bola|Arruma os brinquedos|Manda um beijinho|Brinca às escolas com alguém|O adulto faz de professora.
"""
T["es"] = """
Hola|Adiós|Gracias|Por favor|Sí|No|¿Puedo ir al baño?|Tengo hambre|Tengo sed|Me duele|Me ha hecho daño|Ayúdame, por favor|No entiendo|He terminado|Estoy cansado|Tengo frío|Quiero a mi mamá|Es mío|¿Puedo jugar?|Perdón
¿Quieres jugar conmigo?|¿Cómo te llamas?|Me toca a mí|Espérame|Yo también|Otra vez|¿Qué es?|No quiero|Estoy contento|Estoy triste|Tengo calor|Me he caído|¿Dónde está papá?
Escucha|Mira|Chis|Siéntate|Levántate|Ven aquí|Ponte en la fila|Da la mano|A recoger|Lávate las manos|Ponte el abrigo|Espera tu turno|Levanta el dedo|Cuidado|Despacio|Para|Es hora de comer|Es hora de la siesta|Es la hora del recreo|Muy bien
¿Estás bien?|Vamos a cantar|Vamos a dibujar|Cierra los ojos|Comparte con los amigos|No se pega|Ponte las zapatillas|Bebe agua|Di gracias|Mamá va a venir|Suénate la nariz|Termina tu plato
la maestra|la ayudante de la maestra|los amigos|el peluche preferido|la mochila|la escuela|la merienda|el lápiz|el libro|los zapatos|el patio|el tobogán|el comedor|el balón|los juguetes|la silla|las tijeras
rojo|azul|amarillo|verde|naranja|rosa|negro|blanco
uno|dos|tres|cuatro|cinco|seis|siete|ocho
Levanta los brazos|Da palmas|Salta|Da una vuelta|Camina|Corre|Agáchate|Baila|Señala tu nariz|Haz como yo|Vuela como un pájaro|Golpea el suelo con los pies|Tócate los pies|Levanta una pierna
Ve a saludar a alguien|Pide agua|Da las gracias a alguien|Juega con alguien|Pon tu mejor sonrisa|Ve a lavarte las manos|Recoge un juguete|Ve a buscar tu abrigo|Canta una canción|Haz un dibujo|Ve a buscar tu peluche|Enseña tus zapatos|Mira un libro con alguien|Encuentra algo rojo|Encuentra algo azul|Cuenta tus dedos|Baila con alguien|Salta tres veces
Vayan juntos.|Espere a que diga « J'ai soif ».|Dele un objeto pequeño.|Hagan rodar un balón, por turnos.|Luego pongan cara triste.|Nombre el agua, el jabón, la toalla.|Recoja con él.|Deje que se lo ponga solo.|En el idioma que quieran.|Pregúntele: « C'est quoi ? »|Saluden al peluche.|¿De qué color son?|Hablen de las imágenes, sin leer.|Busquen juntos.|Cuente con él, en voz alta.|Pongan su música preferida.|Cuenten: un, deux, trois !
Yo digo|Amigos|Maestra|En clase|La escuela|Gran juego|Colores|Yo cuento|Muévete
Ajustes|Traducción|Velocidad de la voz|Lenta|Normal|Imágenes por pregunta|Palabra escrita|Duración|Sin límite|Con un adulto:|Adulto: pulse 2 segundos para continuar|La guía|Pantalla completa|Cinco minutos al día, con un adulto.|Hasta pronto
¿En qué juegas?|Teléfono|Ordenador|Dispositivo
Cuento|Buenos días, maestra|Me quito el abrigo|Mamá está aquí|Adiós, maestra|Saluda con la mano|Quítate el abrigo|Date un gran abrazo|Atrapa la pelota|Recoge los juguetes|Manda un beso|Juega a la escuela con alguien|El adulto hace de maestra.
"""
T["en"] = """
Hello|Goodbye|Thank you|Please|Yes|No|Can I go to the toilet?|I'm hungry|I'm thirsty|It hurts|He hurt me|Help me, please|I don't understand|I've finished|I'm tired|I'm cold|I want my mummy|It's mine|Can I play?|Sorry
Do you want to play with me?|What's your name?|My turn|Wait for me|Me too|Again|What is it?|I don't want to|I'm happy|I'm sad|I'm hot|I fell over|Where is daddy?
Listen|Look|Shh|Sit down|Stand up|Come here|Line up|Give me your hand|Time to tidy up|Wash your hands|Put on your coat|Wait your turn|Put your finger up|Careful|Gently|Stop|It's time to eat|It's nap time|It's playtime|Well done
Are you OK?|Let's sing|Let's draw|Close your eyes|Share with your friends|We don't hit|Put on your slippers|Drink some water|Say thank you|Mummy is coming|Blow your nose|Finish your plate
the teacher|the teacher's assistant|the friends|the cuddly toy|the school bag|the school|the afternoon snack|the pencil|the book|the shoes|the playground|the slide|the canteen|the ball|the toys|the chair|the scissors
red|blue|yellow|green|orange|pink|black|white
one|two|three|four|five|six|seven|eight
Put your arms up|Clap your hands|Jump|Turn around|Walk|Run|Crouch down|Dance|Point to your nose|Do as I do|Fly like a bird|Stamp your feet|Touch your feet|Lift one leg
Go and say hello to someone|Ask for some water|Say thank you to someone|Play with someone|Give your best smile|Go and wash your hands|Put a toy away|Go and get your coat|Sing a song|Do a drawing|Go and get your cuddly toy|Show your shoes|Look at a book with someone|Find something red|Find something blue|Count your fingers|Dance with someone|Jump three times
Go together.|Wait for him to say « J'ai soif ».|Give him a small object.|Roll a ball, taking turns.|Then pull a sad face.|Name the water, the soap, the towel.|Tidy up with him.|Let him put it on by himself.|In any language you like.|Ask him: « C'est quoi ? »|Say hello to the toy.|What colour are they?|Talk about the pictures, no reading.|Look together.|Count with him, out loud.|Put on your favourite music.|Count: un, deux, trois !
I say|Friends|Teacher|In class|School|Big game|Colours|I count|Move
Settings|Translation|Voice speed|Slow|Normal|Pictures per question|Written word|Session|No limit|With an adult:|Adult: hold for 2 seconds to continue|The guide|Full screen|Five minutes a day, with an adult.|See you soon
What are you playing on?|Phone|Computer|Device
Story|Good morning, teacher|I'm taking off my coat|Mummy is here|Goodbye, teacher|Wave hello|Take off your coat|Give yourself a big hug|Catch the ball|Put the toys away|Blow a kiss|Play school with someone|You play the teacher.
"""
T["uk"] = """
Привіт|До побачення|Дякую|Будь ласка|Так|Ні|Можна мені в туалет?|Я хочу їсти|Я хочу пити|Мені боляче|Він зробив мені боляче|Допоможи мені, будь ласка|Я не розумію|Я закінчив|Я втомився|Мені холодно|Я хочу до мами|Це моє|Можна мені погратися?|Вибач
Хочеш гратися зі мною?|Як тебе звати?|Моя черга|Зачекай на мене|Я теж|Ще раз|Що це?|Я не хочу|Я радий|Мені сумно|Мені жарко|Я впав|Де тато?
Слухай|Дивися|Тихо|Сядь|Встань|Іди сюди|Стань у ряд|Дай руку|Прибираємо|Помий руки|Одягни пальто|Зачекай своєї черги|Підніми палець|Обережно|Потихеньку|Зупинись|Час їсти|Час спати|Перерва|Молодець
Усе гаразд?|Співаємо|Малюємо|Заплющ очі|Ділися з друзями|Не можна битися|Взуй капці|Попий води|Скажи дякую|Мама прийде|Висякай ніс|Доїж усе
вихователька|помічниця виховательки|друзі|улюблена іграшка|рюкзак|школа|полуденок|олівець|книжка|взуття|шкільне подвір'я|гірка|їдальня|м'яч|іграшки|стілець|ножиці
червоний|синій|жовтий|зелений|помаранчевий|рожевий|чорний|білий
один|два|три|чотири|п'ять|шість|сім|вісім
Підніми руки|Поплескай у долоні|Стрибай|Покрутися|Іди|Біжи|Присядь|Танцюй|Покажи свій ніс|Роби, як я|Лети, як пташка|Потупай ногами|Торкнися своїх стоп|Підніми одну ногу
Піди привітайся з кимось|Попроси води|Скажи комусь дякую|Пограйся з кимось|Усміхнися якнайкраще|Піди помий руки|Прибери іграшку|Принеси своє пальто|Заспівай пісню|Намалюй малюнок|Принеси улюблену іграшку|Покажи своє взуття|Подивися книжку з кимось|Знайди щось червоне|Знайди щось синє|Порахуй пальці|Потанцюй з кимось|Стрибни тричі
Підіть разом.|Зачекайте, поки він скаже « J'ai soif ».|Дайте йому маленький предмет.|Котіть м'яч по черзі.|Потім зробіть сумне обличчя.|Називайте воду, мило, рушник.|Приберіть разом із ним.|Нехай одягне сам.|Будь-якою мовою.|Запитайте його: « C'est quoi ? »|Привітайтеся з іграшкою.|Якого воно кольору?|Говоріть про малюнки, не читаючи.|Шукайте разом.|Рахуйте з ним уголос.|Увімкніть улюблену музику.|Рахуйте: un, deux, trois !
Я кажу|Друзі|Вихователька|У класі|Школа|Велика гра|Кольори|Я рахую|Рухайся
Налаштування|Переклад|Швидкість голосу|Повільна|Звичайна|Картинок у запитанні|Написане слово|Тривалість|Без обмежень|Разом із дорослим:|Дорослий: тримайте 2 секунди, щоб продовжити|Посібник|На весь екран|П'ять хвилин на день, разом із дорослим.|До зустрічі
На чому ти граєш?|Телефон|Комп'ютер|Пристрій
Історія|Добрий день, вчителько|Я знімаю пальто|Мама тут|До побачення, вчителько|Помахай рукою|Зніми пальто|Міцно обійми себе|Злови м'яч|Прибери іграшки|Пошли поцілунок|Пограй з кимось у школу|Ви граєте роль вчительки.
"""
T["ru"] = """
Привет|До свидания|Спасибо|Пожалуйста|Да|Нет|Можно мне в туалет?|Я хочу есть|Я хочу пить|Мне больно|Он сделал мне больно|Помоги мне, пожалуйста|Я не понимаю|Я закончил|Я устал|Мне холодно|Я хочу к маме|Это моё|Можно мне поиграть?|Извини
Хочешь поиграть со мной?|Как тебя зовут?|Моя очередь|Подожди меня|Я тоже|Ещё раз|Что это?|Я не хочу|Я рад|Мне грустно|Мне жарко|Я упал|Где папа?
Слушай|Смотри|Тихо|Сядь|Встань|Иди сюда|Встань в ряд|Дай руку|Убираем|Помой руки|Надень пальто|Подожди своей очереди|Подними палец|Осторожно|Потихоньку|Перестань|Пора кушать|Пора спать|Перемена|Молодец
Всё хорошо?|Поём|Рисуем|Закрой глаза|Делись с друзьями|Драться нельзя|Надень тапочки|Попей воды|Скажи спасибо|Мама придёт|Высморкайся|Доешь всё
воспитательница|помощница воспитательницы|друзья|любимая игрушка|рюкзак|школа|полдник|карандаш|книга|обувь|школьный двор|горка|столовая|мяч|игрушки|стул|ножницы
красный|синий|жёлтый|зелёный|оранжевый|розовый|чёрный|белый
один|два|три|четыре|пять|шесть|семь|восемь
Подними руки|Похлопай в ладоши|Прыгай|Покружись|Иди|Беги|Присядь|Танцуй|Покажи свой нос|Делай, как я|Лети, как птичка|Потопай ногами|Дотронься до стоп|Подними одну ногу
Пойди поздоровайся с кем-нибудь|Попроси воды|Скажи кому-нибудь спасибо|Поиграй с кем-нибудь|Улыбнись как можно лучше|Пойди помой руки|Убери игрушку|Принеси своё пальто|Спой песню|Нарисуй рисунок|Принеси любимую игрушку|Покажи свою обувь|Посмотри книгу с кем-нибудь|Найди что-нибудь красное|Найди что-нибудь синее|Посчитай пальцы|Потанцуй с кем-нибудь|Прыгни три раза
Пойдите вместе.|Подождите, пока он скажет « J'ai soif ».|Дайте ему маленький предмет.|Катайте мяч по очереди.|Потом сделайте грустное лицо.|Называйте воду, мыло, полотенце.|Уберите вместе с ним.|Пусть наденет сам.|На любом языке.|Спросите его: « C'est quoi ? »|Поздоровайтесь с игрушкой.|Какого она цвета?|Говорите о картинках, не читая.|Ищите вместе.|Считайте с ним вслух.|Включите любимую музыку.|Считайте: un, deux, trois !
Я говорю|Друзья|Воспитатель|В классе|Школа|Большая игра|Цвета|Я считаю|Двигайся
Настройки|Перевод|Скорость голоса|Медленная|Обычная|Картинок в вопросе|Написанное слово|Длительность|Без ограничений|Вместе со взрослым:|Взрослый: удерживайте 2 секунды, чтобы продолжить|Руководство|На весь экран|Пять минут в день, вместе со взрослым.|До скорого
На чём ты играешь?|Телефон|Компьютер|Устройство
История|Здравствуйте, учительница|Я снимаю пальто|Мама здесь|До свидания, учительница|Помаши рукой|Сними пальто|Крепко обними себя|Поймай мяч|Убери игрушки|Пошли поцелуй|Поиграй с кем-нибудь в школу|Вы играете роль учительницы.
"""
T["ro"] = """
Bună|La revedere|Mulțumesc|Te rog|Da|Nu|Pot să merg la toaletă?|Mi-e foame|Mi-e sete|Mă doare|M-a lovit|Ajută-mă, te rog|Nu înțeleg|Am terminat|Sunt obosit|Mi-e frig|O vreau pe mama|E al meu|Pot să mă joc?|Scuze
Vrei să te joci cu mine?|Cum te cheamă?|E rândul meu|Așteaptă-mă|Și eu|Încă o dată|Ce e asta?|Nu vreau|Sunt bucuros|Sunt trist|Mi-e cald|Am căzut|Unde e tata?
Ascultă|Privește|Șșș|Așază-te|Ridică-te|Vino aici|Intră în rând|Dă mâna|Strângem|Spală-te pe mâini|Pune-ți haina|Așteaptă-ți rândul|Ridică degetul|Atenție|Încet|Oprește-te|E ora mesei|E ora de somn|E pauză|Bravo
Ești bine?|Cântăm|Desenăm|Închide ochii|Împarte cu prietenii|Nu lovim|Pune-ți papucii|Bea apă|Spune mulțumesc|Mama o să vină|Suflă-ți nasul|Termină din farfurie
învățătoarea|ajutoarea învățătoarei|prietenii|jucăria preferată de pluș|ghiozdanul|școala|gustarea|creionul|cartea|pantofii|curtea școlii|toboganul|cantina|mingea|jucăriile|scaunul|foarfeca
roșu|albastru|galben|verde|portocaliu|roz|negru|alb
unu|doi|trei|patru|cinci|șase|șapte|opt
Ridică brațele|Bate din palme|Sari|Învârte-te|Mergi|Aleargă|Ghemuiește-te|Dansează|Arată-ți nasul|Fă ca mine|Zboară ca o pasăre|Bate din picioare|Atinge-ți picioarele|Ridică un picior
Du-te și salută pe cineva|Cere apă|Spune-i cuiva mulțumesc|Joacă-te cu cineva|Zâmbește cât poți de frumos|Du-te și spală-te pe mâini|Strânge o jucărie|Adu-ți haina|Cântă un cântec|Fă un desen|Adu-ți jucăria de pluș|Arată-ți pantofii|Uită-te la o carte cu cineva|Găsește ceva roșu|Găsește ceva albastru|Numără-ți degetele|Dansează cu cineva|Sari de trei ori
Mergeți împreună.|Așteptați să spună « J'ai soif ».|Dați-i un obiect mic.|Rostogoliți o minge, pe rând.|Apoi faceți o față tristă.|Numiți apa, săpunul, prosopul.|Strângeți împreună cu el.|Lăsați-l să o pună singur.|În ce limbă doriți.|Întrebați-l: « C'est quoi ? »|Salutați jucăria.|Ce culoare au?|Vorbiți despre imagini, fără să citiți.|Căutați împreună.|Numărați cu el, cu voce tare.|Puneți muzica preferată.|Numărați: un, deux, trois !
Eu spun|Prieteni|Învățătoarea|În clasă|Școala|Jocul mare|Culori|Eu număr|Mișcă-te
Setări|Traducere|Viteza vocii|Lentă|Normală|Imagini per întrebare|Cuvântul scris|Durata|Fără limită|Cu un adult:|Adult: apăsați 2 secunde pentru a continua|Ghidul|Ecran complet|Cinci minute pe zi, cu un adult.|Pe curând
Pe ce te joci?|Telefon|Calculator|Dispozitiv
Poveste|Bună ziua, doamna educatoare|Îmi dau jos haina|Mama e aici|La revedere, doamna educatoare|Fă cu mâna|Dă-ți jos haina|Îmbrățișează-te tare|Prinde mingea|Strânge jucăriile|Trimite un pupic|Joacă-te de-a școala cu cineva|Dumneavoastră sunteți educatoarea.
"""
T["fa"] = """
سلام|خداحافظ|تشکر|لطفاً|بلی|نه|می‌توانم تشناب بروم؟|گرسنه هستم|تشنه هستم|درد دارم|او مرا افگار کرد|لطفاً کمکم کن|نمی‌فهمم|تمام کردم|خسته هستم|خنک می‌خورم|مادرم را می‌خواهم|این از من است|می‌توانم بازی کنم؟|ببخشید
می‌خواهی با من بازی کنی؟|نامت چیست؟|نوبت من است|منتظرم باش|من هم|یک بار دیگر|این چیست؟|نمی‌خواهم|خوشحال هستم|غمگین هستم|گرمم است|افتادم|پدر کجاست؟
گوش کن|نگاه کن|هیس|بنشین|ایستاده شو|اینجا بیا|در قطار ایستاده شو|دستت را بده|جمع می‌کنیم|دست‌هایت را بشوی|بالاپوشت را بپوش|منتظر نوبتت باش|انگشتت را بالا کن|احتیاط|آهسته|بس کن|وقت نان خوردن است|وقت خواب است|وقت تفریح است|آفرین
خوب هستی؟|آهنگ می‌خوانیم|رسم می‌کنیم|چشم‌هایت را ببند|با دوستانت شریک کن|زدن اجازه نیست|چپلک‌هایت را بپوش|آب بنوش|بگو تشکر|مادر می‌آید|بینی‌ات را پاک کن|غذایت را تمام کن
معلم|دستیار معلم|دوستان|گدی دوست‌داشتنی|بکس مکتب|مکتب|عصرانه|پنسل|کتاب|بوت‌ها|صحن مکتب|لخشک|طعام‌خانه|توپ|بازیچه‌ها|چوکی|قیچی
سرخ|آبی|زرد|سبز|نارنجی|گلابی|سیاه|سفید
یک|دو|سه|چهار|پنج|شش|هفت|هشت
بازوهایت را بالا کن|کف بزن|خیز بزن|چرخ بزن|راه برو|بدو|چمباتمه بزن|برقص|بینی‌ات را نشان بده|مثل من کن|مثل پرنده پرواز کن|پاهایت را به زمین بکوب|به پاهایت دست بزن|یک پایت را بالا کن
برو به کسی سلام بگو|آب بخواه|از کسی تشکر کن|با کسی بازی کن|زیباترین لبخندت را بزن|برو دست‌هایت را بشوی|یک بازیچه را جمع کن|برو بالاپوشت را بیاور|یک آهنگ بخوان|یک رسم بکش|برو گدی‌ات را بیاور|بوت‌هایت را نشان بده|با کسی یک کتاب ببین|یک چیز سرخ پیدا کن|یک چیز آبی پیدا کن|انگشت‌هایت را حساب کن|با کسی برقص|سه بار خیز بزن
با هم بروید.|صبر کنید تا بگوید « J'ai soif ».|یک چیز کوچک به او بدهید.|به نوبت توپ را بغلتانید.|بعد چهرهٔ غمگین بگیرید.|آب، صابون و دستمال را نام بگیرید.|همراهش جمع کنید.|بگذارید خودش بپوشد.|به هر زبانی که می‌خواهید.|از او بپرسید: « C'est quoi ? »|به گدی سلام بگویید.|چه رنگ دارند؟|دربارهٔ تصویرها گپ بزنید، بدون خواندن.|با هم پیدا کنید.|با او به آواز بلند حساب کنید.|موسیقی دلخواهتان را بگذارید.|حساب کنید: un, deux, trois !
من می‌گویم|دوستان|معلم|در صنف|مکتب|بازی بزرگ|رنگ‌ها|من حساب می‌کنم|حرکت کن
تنظیمات|ترجمه|سرعت صدا|آهسته|عادی|تعداد تصویر در هر سوال|کلمهٔ نوشته‌شده|مدت|بدون محدودیت|با یک بزرگسال:|بزرگسال: برای ادامه ۲ ثانیه فشار دهید|رهنما|تمام صفحه|پنج دقیقه در روز، با یک بزرگسال.|به زودی می‌بینیم
با چه بازی می‌کنی؟|تلفون|کمپیوتر|دستگاه
قصه|صبح بخیر معلم جان|بالاپوشم را می‌کشم|مادرم اینجاست|خداحافظ معلم جان|دست تکان بده|بالاپوشت را بکش|خودت را محکم بغل کن|توپ را بگیر|بازیچه‌ها را جمع کن|یک بوسه بفرست|با کسی مکتب‌بازی کن|شما نقش معلم را بازی کنید.
"""
T["zh"] = """
你好|再见|谢谢|请|是|不|我可以去厕所吗？|我饿了|我渴了|我疼|他弄疼我了|请帮帮我|我不明白|我做完了|我累了|我冷|我要妈妈|这是我的|我可以玩吗？|对不起
你想和我一起玩吗？|你叫什么名字？|轮到我了|等等我|我也是|再来一次|这是什么？|我不要|我很开心|我很难过|我热|我摔倒了|爸爸在哪里？
听|看|嘘|坐下|站起来|过来|排好队|把手给我|我们收拾东西|去洗手|穿上外套|等轮到你|举起手指|小心|轻一点|停下|该吃饭了|该午睡了|课间休息了|真棒
你好吗？|我们唱歌|我们画画|闭上眼睛|和小朋友分享|不能打人|穿上拖鞋|喝点水|说谢谢|妈妈会来的|擤擤鼻子|把饭吃完
女老师|老师的助理|小朋友们|安抚玩具|书包|学校|下午点心|铅笔|书|鞋子|操场|滑梯|食堂|球|玩具|椅子|剪刀
红色|蓝色|黄色|绿色|橙色|粉色|黑色|白色
一|二|三|四|五|六|七|八
举起双臂|拍拍手|跳|转个圈|走|跑|蹲下|跳舞|指指你的鼻子|跟我做|像小鸟一样飞|跺跺脚|摸摸你的脚|抬起一条腿
去跟别人打个招呼|要一杯水|对别人说谢谢|和别人一起玩|露出最美的笑容|去洗手|收拾一个玩具|去拿你的外套|唱一首歌|画一幅画|去拿你的安抚玩具|给大家看看你的鞋子|和别人一起看书|找一样红色的东西|找一样蓝色的东西|数数你的手指|和别人一起跳舞|跳三下
一起去吧。|等他说 « J'ai soif »。|给他一个小东西。|轮流滚球。|然后做一个难过的表情。|说出水、肥皂、毛巾的名称。|和他一起收拾。|让他自己穿。|用什么语言都可以。|问他：« C'est quoi ? »|跟玩具打个招呼。|鞋子是什么颜色的？|聊聊图画，不用读字。|一起找。|和他一起大声数。|放你们最喜欢的音乐。|一起数：un, deux, trois !
我会说|小朋友|老师|在课堂|学校|大游戏|颜色|我会数|动起来
设置|翻译|语音速度|慢|正常|每题图片数|显示文字|时长|不限时|和大人一起：|大人：长按 2 秒继续|使用指南|全屏|每天五分钟，和大人一起。|再见
你用什么玩？|手机|电脑|设备
故事|老师早上好|我脱外套|妈妈来了|老师再见|挥挥手|脱下外套|紧紧抱抱自己|接住球|收拾玩具|送一个飞吻|和别人玩上学游戏|由您来扮演老师。
"""

def main():
    rows = [l.split("|") for l in FR.strip().split("\n")]
    fr = [t for r in rows for t in r]
    html = open(os.path.join(ROOT, "petit-francais.html"), encoding="utf-8").read()
    block = lambda n, e: json.loads(html.split("/*%s*/" % n)[1].split("/*%s*/" % e)[0])
    used = [it[0] for c in block("DATA", "END") for it in c["items"]] + [c["short"] for c in block("DATA", "END")]
    used += [t for ms in block("MISSIONS", "ENDMISSIONS").values() for m in ms for t in (m[0], m[2])]
    story = block("STORY", "ENDSTORY")
    used += [story["short"]] + [l for s in story["scenes"] for l in s["say"] + [s["do"]]]
    used += re.findall(r'data-t="([^"]+)"', html)
    missing = sorted({key(t) for t in used} - {key(t) for t in fr})
    if missing: sys.exit("not in FR: " + " | ".join(missing))
    os.makedirs(os.path.join(ROOT, "lang"), exist_ok=True)
    for code, text in T.items():
        got = [l.split("|") for l in text.strip().split("\n")]
        for i, (a, b) in enumerate(zip(rows, got), 1):
            if len(a) != len(b): sys.exit("%s line %d: %d texts, expected %d" % (code, i, len(b), len(a)))
        if len(rows) != len(got): sys.exit("%s: %d lines, expected %d" % (code, len(got), len(rows)))
        d = {key(a): b for r, g in zip(rows, got) for a, b in zip(r, g)}
        with open(os.path.join(ROOT, "lang", code + ".json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(d, f, ensure_ascii=False, indent=0)
    print(len(T), "languages,", len(set(fr)), "texts each")

main()
