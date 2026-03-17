import os

# DERİ QUESTIONS (From Chat)
deri_cloze = """Epidermis bazal membran üzerine oturmuş {{c1::keratinleşme}} gösteren çok katlı yassı epitel özelliğindedir;Histoloji - Deri - Epidermis Genel Yapısı
Epidermisin hücrelerine {{c1::keratinosit}} adı verilir;Histoloji - Deri - Epidermis Hücreleri
Keratinositlerde izlenen keratin filamanlarının diğer adı {{c1::tonofibril}} dir;Histoloji - Deri - Epidermis Hücreleri
Keratinositler tarafından depolanan pigment {{c1::melanin}} dir ve melanositler tarafından üretilir;Histoloji - Deri - Epidermis Hücreleri
Keratin 5 ve 14 mutasyonunun neden olduğu hastalık {{c1::Epidermolizis Bulloza Simpleks}} tir;Histoloji - Deri - Keratin Mutasyon Hastalıkları
Keratin 1 ve 10 mutasyonunun neden olduğu hastalık {{c1::epidermolitik hiperkeratoz}} dur;Histoloji - Deri - Keratin Mutasyon Hastalıkları
Epidermisin bazal membrana en yakın tabakası {{c1::Stratum Basale (germinativum)}} dur;Histoloji - Deri - Epidermis Tabakaları
Stratum Basale hücreleri bazal membrana {{c1::hemidesmozom}} larla tutunur;Histoloji - Deri - Epidermis Tabakaları
Stratum Basale'de melanositlerle birlikte izlenen diğer özel hücre {{c1::Merkel hücreleri}} dir;Histoloji - Deri - Epidermis Tabakaları
Epidermis tabakalarından hücreler arası dikensi çıkıntılar (spina) içeren tabaka {{c1::Stratum Spinozum}} dur;Histoloji - Deri - Epidermis Tabakaları
Stratum Spinozum'da yoğun bulunan hücre bağlantısının adı {{c1::desmozom (Bizzazero düğümleri)}} dur;Histoloji - Deri - Epidermis Tabakaları
Langerhans hücrelerinin epidermiste en yoğun bulunduğu tabaka {{c1::Stratum Spinozum}} dur;Histoloji - Deri - Epidermis Tabakaları
Stratum Basale ve Stratum Spinozum'a birlikte verilen ad {{c1::Malpighi tabakası}} dır;Histoloji - Deri - Epidermis Tabakaları
Yoğun mitoz aktivitesinin izlendiği epidermis tabakaları {{c1::Stratum Basale ve Stratum Spinozum (Malpighi tabakası)}} dur;Histoloji - Deri - Epidermis Tabakaları
3-5 katlı poligonal hücre yapısı ve keratohiyalin granüllerinin izlendiği epidermis tabakası {{c1::Stratum Granulozum}} dur;Histoloji - Deri - Epidermis Tabakaları
Stratum Granulozum'da hücre dışına atılan yapılar {{c1::lipitten zengin lamellar cisimler}} dir;Histoloji - Deri - Epidermis Tabakaları
Sadece el ayası ve ayak tabanı gibi kalın deride izlenen epidermis tabakası {{c1::Stratum Lusidum}} dur;Histoloji - Deri - Epidermis Tabakaları
Stratum Lusidum'un şeffaf-parlak görünmesine yol açan madde {{c1::elaidin (elaidik asitin gliserol esteri)}} dir;Histoloji - Deri - Epidermis Tabakaları
Epidermisteki çekirdeksiz ve organelsiz, 15-20 sıralı en dıştaki tabaka {{c1::Stratum Korneum}} dur;Histoloji - Deri - Epidermis Tabakaları
Stratum Korneum hücrelerine verilen özel ad {{c1::korneosit}} tir;Histoloji - Deri - Epidermis Tabakaları
Melanositlerin köken aldığı embriyolojik yapı {{c1::nöral krista}} dır;Histoloji - Deri - Embriyo Kökeni
Melanosit farklılaşmasında rol oynayan transkripsiyon faktörü {{c1::PAX3}} tür;Histoloji - Deri - Embriyo Kökeni
Langerhans hücresinin köken aldığı embriyolojik yapı {{c1::mezoderm (kemik iliği)}} dir;Histoloji - Deri - Embriyo Kökeni
Merkel hücrelerinin köken aldığı embriyolojik yapı {{c1::nöral krista}} tır (bir görüşe göre modifiye keratinosit - yüzey ektodermi);Histoloji - Deri - Embriyo Kökeni
Epidermis ve deri eklerinin (kıl folikülü, tırnak, ter ve yağ bezleri) köken aldığı embriyolojik yapı {{c1::yüzey ektodermi}} dir;Histoloji - Deri - Embriyo Kökeni
Dermis ve hipodermisin köken aldığı embriyolojik yapı {{c1::paraksiyel mezoderm}} dir;Histoloji - Deri - Embriyo Kökeni
Melanositlerdeki melanin keselerinin adı {{c1::melanozom}} dur;Histoloji - Deri - Melanosit
Melanositlerin melanozomlarını keratinositlere aktarma mekanizmasına verilen ad {{c1::sitokrin salgı}} dır;Histoloji - Deri - Melanosit
Melanositlerin epidermis dışında izlendiği yapılar {{c1::göz koroid pleksus, siliyer cisim ve retina}} dır;Histoloji - Deri - Melanosit
Melanin üretimindeki yetersizlik sonucu ortaya çıkan hastalık {{c1::albinizm}} dir;Histoloji - Deri - Melanosit
Langerhans hücrelerinin sitoplazmasındaki tenis raketi şekilli inklüzyonların adı {{c1::Birbeck granülleri}} dir;Histoloji - Deri - Langerhans Hücreleri
Birbeck granülleriyle ilişkili transmembran proteinin adı {{c1::langerin}} dir;Histoloji - Deri - Langerhans Hücreleri
Langerhans hücreleri antijen sunumunu hangi hücrelere yapar: {{c1::T lenfositleri}} ne sunar;Histoloji - Deri - Langerhans Hücreleri
Langerhans hücrelerinin görev aldığı immün reaksiyon tipi {{c1::gecikmiş tip (Tip IV) aşırı duyarlılık}} tır;Histoloji - Deri - Langerhans Hücreleri
Merkel hücrelerinin en yoğun bulunduğu bölgeler {{c1::parmak uçları ve bazı kıl foliküllerinin tabanları}} dır;Histoloji - Deri - Merkel Hücreleri
Merkel hücrelerinin işlev açısından sınıflandırıldığı reseptör tipi {{c1::mekanoreseptör}} dür ve hafif - hızlı dokunma duyusunu alır;Histoloji - Deri - Merkel Hücreleri
Merkel hücresiyle temas eden myelinli sinir lifinin oluşturduğu genişlemiş terminal yapının adı {{c1::Merkel diski}} dir;Histoloji - Deri - Merkel Hücreleri
İki nokta ayrımında önem taşıyan epidermal hücre {{c1::Merkel hücresi}} dir;Histoloji - Deri - Merkel Hücreleri
Melanosit ve Langerhans hücrelerinin aksine keratinositle desmozom bağlantısı kuran epidermal hücre {{c1::Merkel hücresi}} dir;Histoloji - Deri - Epidermis Hücreleri Kıyası
Dermal papilla ile epidermal kabarıklığın birlikte oluşturduğu yapılar {{c1::dermatoglif (parmak izi)}} oluşumunda rol alır;Histoloji - Deri - Dermis Yapısı
Tip I ve III kollajenden zengin gevşek bağ dokusu içeren dermal tabaka {{c1::papillar dermis}} tir;Histoloji - Deri - Dermis Tabakaları
Tip I kollajenden zengin düzensiz sıkı bağ dokusu içeren dermal tabaka {{c1::retiküler dermis}} tir;Histoloji - Deri - Dermis Tabakaları
Meme areolası, penis, skrotum ve perinede retiküler dermiste yağ hücreleri yerine izlenen yapı {{c1::dağınık düz kas}} tır;Histoloji - Deri - Dermis Tabakaları
Retiküler dermisteki kollajen ve elastik liflerin regüler düzenlenmesine verilen ad {{c1::Langer çizgileri}} dir;Histoloji - Deri - Dermis Tabakaları
Adipositlerden oluşan hipodermis tabakasının diğer adı {{c1::panniculus adiposus}} tur;Histoloji - Deri - Dermis Tabakaları
Kılsız derinin dermal papillasında bulunan, düşük frekanslı dokunmayı algılayan kapsüllü reseptör {{c1::Meissner korpuskülü}} dür;Histoloji - Deri - Deri Reseptörleri
Meissner korpuskülünün adaptasyon hızı {{c1::hızlı}} dır ve iletimi {{c1::A tipi liflerle}} gerçekleşir;<br>---<br>Hızlı adaptasyon = çabuk alışma. Pacinian de hızlıdır ama hipodermistedir ve farklı uyarıyı (vibrasyon-basınç) alır.;Histoloji - Deri - Deri Reseptörleri Kıyası
Hipodermis ve retiküler dermisin alt bölümlerinde bulunan soğan kesiti benzeri kapsüllü reseptör {{c1::Pacinian korpuskülü}} dür;Histoloji - Deri - Deri Reseptörleri
Pacinian korpuskülünün aldığı duyular {{c1::kaba dokunma, vibrasyon ve basınç}} tır;Histoloji - Deri - Deri Reseptörleri
Pacinian korpuskülünün rektum ve mesane duvarında uyarılma mekanizması {{c1::gerilme}} dir;Histoloji - Deri - Deri Reseptörleri
Gerilmeyi algılayan, deride ve eklem kapsülünde bulunan kapsüllü reseptör {{c1::Ruffini}} dir;Histoloji - Deri - Deri Reseptörleri
Myelinsiz serbest sinir sonlanmalarının epidermiste girdiği en derin tabaka {{c1::Stratum Granulozum}} dur;Histoloji - Deri - Deri Reseptörleri
Serbest sinir sonlanmalarının kornea dışında izlendiği diğer yapı {{c1::epidermis}} tir;Histoloji - Deri - Deri Reseptörleri
Holokrin salgı yapan deri bezi türü {{c1::yağ bezi}} dir;Histoloji - Deri - Deri Bezleri
Yağ bezinin bağlandığı yapı {{c1::kıl kökü (pilosebasöz kanal aracılığıyla)}} dır;Histoloji - Deri - Deri Bezleri
Ekrin ter bezlerinin innervasyonu {{c1::kolinerjik}} tir;Histoloji - Deri - Deri Bezleri
Ekrin bezlerin mitokondriyum ve glikojenden zengin, su salgısı yapan hücre tipi {{c1::clear (şeffaf) hücreler}} dir;Histoloji - Deri - Deri Bezleri
Ekrin bezlerin glikoprotein (bakterisidal) salgı yapan hücre tipi {{c1::dark (koyu) hücreler}} dir;Histoloji - Deri - Deri Bezleri
Aksilla, pubis ve perianal bölgede bulunan, salgısını kıl folikülüne açan bez türü {{c1::apokrin bez}} dir;Histoloji - Deri - Deri Bezleri
Apokrin bezlerin aktivite kazandığı dönem {{c1::puberte sonrası}} dır ve bu aktivasyon {{c1::seks hormonları}} etkisiyledir;<br>---<br>Ekrin bezler seks hormonundan bağımsız aktiftir.;Histoloji - Deri - Deri Bezleri Kıyası
Apokrin bezlerin salgıladığı kimyasal sinyal maddesi {{c1::feromon}} dur;Histoloji - Deri - Deri Bezleri
Apokrin bezlerde gerçek salgılama mekanizması {{c1::ekrin (merokrin)}} dır — isimlerine rağmen apokrin salgı yapmazlar;Histoloji - Deri - Deri Bezleri
Apokrin bezlerin innervasyonu {{c1::adrenerjik lifler}} le sağlanır;Histoloji - Deri - Deri Bezleri"""

deri_recall = """Epidermis hangi embriyolojik yapıdan köken alır?;Yüzey ektodermi --- Kıl folikülü, tırnak, ter ve yağ bezleri de yüzey ektodermi kökenlidir. Dermis ve hipodermis ise paraksiyel mezodermden gelir.;Histoloji - Deri - Embriyo Kökeni
Dermis ve hipodermis hangi embriyolojik yapıdan köken alır?;Paraksiyel mezoderm --- Epidermis ve ekleri yüzey ektodermi kökenlidir. Melanositler nöral krista, Langerhans hücreleri mezoderm kökenlidir.;Histoloji - Deri - Embriyo Kökeni
Nöral krista kökenli olan ve melanin üretiminden sorumlu deri hücresi ne olarak adlandırılır?;Melanosit --- Bazal tabakaya oturur, dendritik uzantıları Stratum Spinozum'a uzanır. Kıl kökü kabartısındaki nöral krista hücreleri PAX3 transkripsiyon faktörü aracılığıyla farklılaşır.;Histoloji - Deri - Melanosit
Melanosit farklılaşmasını yöneten transkripsiyon faktörü hangisidir?;PAX3 --- Kıl kökü kabartısındaki nöral krista hücrelerinde üretilir. PAX3 ekspresyonu melanosit seriye özgü ilk tetikleyicidir.;Histoloji - Deri - Melanosit
Kemik iliği kökenli olup epidermiste antijen sunan dendritik hücre ne olarak adlandırılır?;Langerhans hücresi --- Stratum Spinozum'da yoğundur. Antijeni fagosite edip bölgesel lenf nodlarında T lenfositlerine sunar. Gecikmiş tip (Tip IV) aşırı duyarlılıkta görev alır.;Histoloji - Deri - Langerhans Hücreleri
Langerhans hücrelerinin sitoplazmasındaki tenis raketi şekilli inklüzyonlar ne olarak adlandırılır?;Birbeck granülleri --- Transmembran proteini langerin ile ilişkilidir. Bu granüller Langerhans hücresine özgü ultrastrüktürel belirteçtir.;Histoloji - Deri - Langerhans Hücreleri
Langerhans hücresinin Birbeck granülleriyle ilişkili transmembran proteini hangisidir?;Langerin --- Birbeck granülleri langerin aracılığıyla oluşur. Bu protein Langerhans hücresine özgü immünohistokimyasal belirteç olarak da kullanılır.;Histoloji - Deri - Langerhans Hücreleri
Langerhans hücreleri gecikmiş tip aşırı duyarlılıkta hangi hücreye antijen sunar?;T lenfositleri --- Antijeni epidermiste fagosite eder, bölgesel lenf noduna göç eder, orada T hücresine sunar. Bu süreç kontakt dermatit gibi Tip IV reaksiyonların temelidir.;Histoloji - Deri - Langerhans Hücreleri
Parmak uçlarında yoğun bulunan, hafif ve hızlı dokunma duyusunu alan mekanoreseptör hücre ne olarak adlandırılır?;Merkel hücresi --- Bazal tabakaya oturur. Myelinli sinir lifleri myelininden kurtularak bazal membranı geçer ve Merkel hücresi tabanında Merkel diskini oluşturur. İki nokta ayrımında kritiktir.;Histoloji - Deri - Merkel Hücreleri
Merkel hücresiyle temas eden myelinli aksonun genişlemiş terminal yapısı ne olarak adlandırılır?;Merkel diski --- Merkel hücresi bazal tabakaya hemidesmozomlarla tutunur. Merkel diski bu hücrenin altında oluşan sinaptik bölgedir.;Histoloji - Deri - Merkel Hücreleri
Melanosit ve Langerhans hücresinden farklı olarak keratinositle desmozom bağlantısı kuran epidermal hücre hangisidir?;Merkel hücresi --- Melanositler ve Langerhans hücreleri keratinositle desmozom bağlantısı kurmazken Merkel hücresi bu bağlantıyı kurar. Bu fark sınavda sık soru kaynağıdır.;Histoloji - Deri - Epidermis Hücreleri Kıyası
Stratum Basale hücreleri bazal membrana hangi bağlantı yapısıyla tutunur?;Hemidesmozom --- Stratum Basale kök hücre deposudur, yoğun proliferasyon gösterir. Melanositler ve Merkel hücreleri bu tabakada izlenir.;Histoloji - Deri - Epidermis Tabakaları
Hücreler arası desmozomların (Bizzazero düğümleri) en yoğun izlendiği epidermis tabakası hangisidir?;Stratum Spinozum --- Dikensi (spina) çıkıntılar bu bağlantılar sayesinde oluşur. Langerhans hücreleri de burada yoğundur.;Histoloji - Deri - Epidermis Tabakaları
Stratum Basale ve Stratum Spinozum'un birlikte adlandırıldığı tabaka ne olarak adlandırılır?;Malpighi tabakası --- Bu iki tabakada yoğun mitoz izlenir. Epidermisin proliferatif rezervi burada bulunur.;Histoloji - Deri - Epidermis Tabakaları
Keratohiyalin granüllerinin ve lipitten zengin lamellar cisimlerin izlendiği epidermis tabakası hangisidir?;Stratum Granulozum --- Organeller ve çekirdek kaybolmaya başlar. Lamellar cisimler hücre dışına atılarak su bariyeri oluşturur.;Histoloji - Deri - Epidermis Tabakaları
Sadece kalın deride (el ayası, ayak tabanı) izlenen ve elaidin içeriği nedeniyle parlak görünen epidermis tabakası ne olarak adlandırılır?;Stratum Lusidum --- Stratum Korneum'un hemen altında yer alır. İnce deride bu tabaka izlenmez.;Histoloji - Deri - Epidermis Tabakaları
Keratin 5 ve 14 genlerindeki mutasyonun yol açtığı hastalık ne olarak adlandırılır?;Epidermolizis Bulloza Simpleks --- Keratin 1-10 mutasyonu epidermolitik hiperkeratoza neden olur. Her ikisi de epidermolitik hastalık grubundadır.;Histoloji - Deri - Keratin Mutasyon Hastalıkları
Keratin 1 ve 10 genlerindeki mutasyonun yol açtığı hastalık ne olarak adlandırılır?;Epidermolitik hiperkeratoz --- Keratin 5-14 mutasyonu Epidermolizis Bulloza Simpleks'e neden olur. Epidermolizis bulloza Stratum Basale'yi etkilerken epidermolitik hiperkeratoz Stratum Spinozum-Granulozum seviyesini etkiler.;Histoloji - Deri - Keratin Mutasyon Hastalıkları
Melanositlerin melanozomlarını keratinositlere doğrudan aktarma mekanizması ne olarak adlandırılır?;Sitokrin salgı --- Melanositlerin dendritik uzantıları bu aktarımı sağlar. Keratinosit melanini depo eder. Bu mekanizma ekzositoz veya fagositozdan farklıdır.;Histoloji - Deri - Melanosit
Melanin üretiminin yetersizliğiyle ortaya çıkan hastalık ne olarak adlandırılır?;Albinizm --- Melanosit sayısı normaldir, melanin sentezi bozuktur. Tirosinaz enzim defekti en sık nedenidir.;Histoloji - Deri - Melanosit
Dermise doğru uzanan epidermal girintilerin adı nedir?;Epidermal kabartı (ridge) --- Epidermise doğru uzanan dermal girintiler ise dermal papilla adını alır. Her ikisi birlikte parmak izi (dermatoglif) oluşumuna katkıda bulunur.;Histoloji - Deri - Dermis-Epidermis Sınırı
Tip I ve III kollajenden zengin gevşek bağ dokusu içeren, bazal membranın hemen altındaki dermal tabaka ne olarak adlandırılır?;Papillar dermis --- Daha derinde Tip I kollajenden zengin düzensiz sıkı bağ dokusu olan retiküler dermis yer alır. Meissner korpuskülleri papillar dermiste bulunur.;Histoloji - Deri - Dermis Tabakaları
Retiküler dermisteki kollajen ve elastik liflerin regüler düzenlenmesine ne ad verilir?;Langer çizgileri --- Cerrahi kesiler Langer çizgilerine paralel yapılırsa yara izi minimal olur. Bu çizgiler deri gerginlik hatlarını gösterir.;Histoloji - Deri - Dermis Tabakaları
Meme areolası, penis, skrotum ve perinede retiküler dermiste yağ hücreleri yerine ne izlenir?;Dağınık düz kas --- Bu düz kas liflerinin kasılması derinin buruşuk görünmesine neden olur.;Histoloji - Deri - Dermis Tabakaları
Adipositlerden oluşan hipodermis tabakasının diğer adı nedir?;Panniculus adiposus --- Hipodermis paraksiyel mezoderm kökenlidir. Bazı kaynaklar hipodermisin dermisin bir bölümü olduğunu belirtir.;Histoloji - Deri - Dermis Tabakaları
Kılsız derinin dermal papillasında bulunan, düşük frekanslı dokunmayı algılayan kapsüllü reseptör ne olarak adlandırılır?;Meissner korpuskülü --- Hızlı adaptasyon gösterir. İletimi A tipi liflerle olur. Schwann hücreleri içerir. Dudaklar ve el-ayak gibi taktil hassas bölgelerde yoğundur.;Histoloji - Deri - Deri Reseptörleri
Meissner ile Pacinian korpuskülleri adaptasyon hızı açısından nasıl karşılaştırılır?;Her ikisi de hızlı adaptasyon gösterir --- Meissner: kılsız derinin papillar dermisinde, düşük frekanslı dokunma. Pacinian: hipodermis-retiküler dermis altında, vibrasyon ve basınç. Yavaş adaptasyon gösterenler: Ruffini ve Merkel diski.;Histoloji - Deri - Deri Reseptörleri Kıyası
Hipodermiste ve retiküler dermisin alt bölümlerinde bulunan, kuru soğan kesiti görünümündeki lamelli kapsüllü reseptör ne olarak adlandırılır?;Pacinian korpuskülü --- Kaba dokunma, vibrasyon ve basıncı algılar. Rektum ve mesane duvarında da bulunur ve orada gerilmeyle uyarılır.;Histoloji - Deri - Deri Reseptörleri
Gerilmeyi algılayan, deride ve eklem kapsülünde bulunan, yavaş adaptasyonlu kapsüllü reseptör ne olarak adlandırılır?;Ruffini reseptörü --- Yavaş uyum grubundadır (Merkel diski ve kıl folikülü reseptörü de yavaş). Meissner ve Pacinian hızlı adaptasyon gösterir.;Histoloji - Deri - Deri Reseptörleri
Myelinsiz serbest sinir sonlanmalarının epidermiste girdiği maksimum derinlikteki tabaka hangisidir?;Stratum Granulozum --- Hafif basınç, temas ve sıcaklık duyusunu algılar. Kornea tek istisna olup yalnızca serbest sinir sonlanması içerir.;Histoloji - Deri - Deri Reseptörleri
Holokrin salgı yapan ve kıl köküne pilosebasöz kanalla bağlanan deri bezi türü ne olarak adlandırılır?;Yağ bezi (sebaceous gland) --- Holokrin salgı: hücrenin kendisi salgı ürünü haline gelir. Ter bezleri ekrin-merokrin yolla salgılar.;Histoloji - Deri - Deri Bezleri
Ekrin ter bezlerinin innervasyonu ne tip liflerle sağlanır?;Kolinerjik lifler --- Apokrin bezler adrenerjik liflerle innerve edilir. Bu fark ter bezleri arası kritik kıyas noktasıdır.;Histoloji - Deri - Deri Bezleri Kıyası
Ekrin bezlerdeki mitokondriyum ve glikojenden zengin, su salgısı yapan hücre tipi ne olarak adlandırılır?;Clear (şeffaf) hücreler --- Dark (koyu) hücreler glikoprotein - bakterisidal salgı üretir. İkisi birlikte ekrin bezin salgı birimini oluşturur.;Histoloji - Deri - Deri Bezleri
Aksilla, pubis ve perianal bölgede bulunup salgısını kıl folikülüne açan bez türü ne olarak adlandırılır?;Apokrin bez --- Puberte sonrası seks hormonları etkisiyle aktive olur. Feromon salgılar. Kötü koku bakterilerin salgıyı parçalaması sonucu oluşur.;Histoloji - Deri - Deri Bezleri
Apokrin bezlerin isminde "apokrin" geçmesine rağmen gerçek salgılama mekanizması nedir?;Ekrin (merokrin) salgı --- Apokrin isimlendirme tarihsel bir hata sonucu yerleşmiştir. Gerçek apokrin salgı (apikal sitoplazmayı kaybetme) bu bezlerde görülmez.;Histoloji - Deri - Deri Bezleri
Apokrin bezlerde salgılanan ve feromon işlevi gören kimyasal sinyal maddesi hangisidir?;Feromon --- Feromon salgısı apokrin bezlere özgüdür. Kötü kokuyu feromon değil, bakterilerin salgıyı parçalaması oluşturur.;Histoloji - Deri - Deri Bezleri"""

base_dir = r"C:\Users\FURKAN\Desktop\DUS\Histoloji"

# 1. ADD DERİ
deri_folder = os.path.join(base_dir, "Ünite 7 - Deri")
os.makedirs(deri_folder, exist_ok=True)
with open(os.path.join(deri_folder, "cloze.txt"), "a", encoding="utf-8") as f:
    f.write("\n" + deri_cloze + "\n")
with open(os.path.join(deri_folder, "Aktif_Recall_Sorulari.txt"), "a", encoding="utf-8") as f:
    f.write("\n" + deri_recall + "\n")

# 2. ADD SİNDİRİM (Scan Folder)
sindirim_source = r"C:\Users\FURKAN\Downloads\Chrome\sindirim"
sindirim_dest = os.path.join(base_dir, "Ünite 5 - Sindirim")
os.makedirs(sindirim_dest, exist_ok=True)

for file in os.listdir(sindirim_source):
    file_lower = file.lower()
    src_path = os.path.join(sindirim_source, file)
    
    # Generic mapping
    if "cloze" in file_lower:
        dest_filename = "cloze.txt"
    elif "aktif" in file_lower or "recall" in file_lower:
        dest_filename = "Aktif_Recall_Sorulari.txt"
    else:
        continue # skip unknown
        
    with open(src_path, "r", encoding="utf-8") as rf:
        content = rf.read()
    
    with open(os.path.join(sindirim_dest, dest_filename), "a", encoding="utf-8") as wf:
        wf.write("\n" + content + "\n")

print("Deri and Sindirim integration complete.")
