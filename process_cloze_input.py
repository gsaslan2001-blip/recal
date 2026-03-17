import os

raw_text = """
Işık mikroskopide yaygın kullanılan fiksatif {{c1::formaldehit}} olup %37'lik çözeltisi {{c2::formalin}} adını alır;Histoloji - Hücre-Doku İnceleme - Fiksasyon
Işık mikroskobide kullanılan %10'luk formalin'in pH tampon maddesi {{c1::fosfat}}'tır;Histoloji - Hücre-Doku İnceleme - Fiksasyon
Elektron mikroskobide kullanılan fiksatifler {{c1::gluteraldehit}} ve {{c1::osmiyum tetroksit}}'tir<br>---<br>Osmiyum tetroksit özellikle lipidler için kullanılır ve elektron tutuculuk gösterir;Histoloji - Hücre-Doku İnceleme - Fiksasyon
Osmiyum tetroksit'in elektron mikroskobi dışında kullandığı alan {{c1::lipidlerin ışık mikroskobisi}}'dir;Histoloji - Hücre-Doku İnceleme - Fiksasyon
En yaygın histoloji boyası {{c1::Hematoksilin-Eosin (HE)}}'dir;Histoloji - Hücre-Doku İnceleme - Boyama
Hematoksilin'in yükü {{c1::net pozitif}} olup boyama özelliği {{c1::bazik}}tir;Histoloji - Hücre-Doku İnceleme - Boyama
Eosin'in yükü {{c1::net negatif}} olup boyama özelliği {{c1::asit}}tir;Histoloji - Hücre-Doku İnceleme - Boyama
Bazik boyalar {{c1::anyonik (negatif yüklü)}} bölgeleri boyarken asit boyalar {{c1::katyonik (pozitif yüklü)}} bölgeleri boyar;Histoloji - Hücre-Doku İnceleme - Boyama
Baz boyanan dokulara {{c1::bazofil}}, asit boyananlara {{c1::asidofil}} denir;Histoloji - Hücre-Doku İnceleme - Boyama
Karbonhidrat, glikojen, bazal membran, mukus ve retiküler lifleri boyayan yöntem {{c1::PAS (Periyodik asit Schiff)}}'tir;Histoloji - Hücre-Doku İnceleme - Boyama
Mast hücresi ve bazofil granüllerini, kıkırdak ara maddesini metakromatik boyayan yöntem {{c1::Toluidin mavisi}}'dir;Histoloji - Hücre-Doku İnceleme - Boyama
Elastik lifleri boyayan yöntemler {{c1::Weigert, Orsein ve Verhoeff}}'dır;Histoloji - Hücre-Doku İnceleme - Boyama
Retiküler lifleri ve sinir liflerini boyayan yöntem {{c1::gümüşleme}}'dir;Histoloji - Hücre-Doku İnceleme - Boyama
Yağ dokusu boyayan yöntemler {{c1::Oil red O ve Sudan black}}'dir;Histoloji - Hücre-Doku İnceleme - Boyama
Kan yaymasını boyayan yöntemler {{c1::Giemsa, Wright ve Romanovsky}}'dır;Histoloji - Hücre-Doku İnceleme - Boyama
DNA'daki deoksiriboz'u boyayan yöntem {{c1::Feulgen}}'dir;Histoloji - Hücre-Doku İnceleme - Boyama
RNA'yı boyayan yöntem {{c1::Pironin}}'dir;Histoloji - Hücre-Doku İnceleme - Boyama
Mitokondriyon'u boyayan yöntem {{c1::demirli hematoksilin}}'dir;Histoloji - Hücre-Doku İnceleme - Boyama
Mallory boyamasında kollajen'i boyayan komponent {{c1::anilin mavisi}}'dir;Histoloji - Hücre-Doku İnceleme - Boyama
Mallory boyamasında sitoplazma'yı boyayan komponent {{c1::asit fuksin}}'dir;Histoloji - Hücre-Doku İnceleme - Boyama
Mallory boyamasında eritrosit'i boyayan komponent {{c1::Orange G}}'dir;Histoloji - Hücre-Doku İnceleme - Boyama
Toluidin mavisi gibi bazik boyaların, dokunun polianyonik bölgelerinden ötürü rengini değiştirmesine {{c1::metakromazi}} denir;Histoloji - Hücre-Doku İnceleme - Boyama
Hyalin kıkırdak ara maddesi ve mast hücresi granülleri {{c1::metakromatik}} boyanır;Histoloji - Hücre-Doku İnceleme - Boyama
Bir proteinin antijenik bölgelerine karşı geliştirilmiş antikorlar kullanılarak işaretlemeye {{c1::immün işaretleme (boyama)}} adı verilir;Histoloji - Hücre-Doku İnceleme - İmmünhistokimya
Rutin tespit-takipte kaybolan doku bileşenleri {{c1::lipidler, glikojen, proteoglikan ve glikoprotein}}'dir;Histoloji - Hücre-Doku İnceleme - Fiksasyon
Hücre zarının modeli {{c1::modifiye sıvı mozaik modeli}}'dir;Histoloji - Hücre - Hücre Zarı
Hücre zarının temel yapısı {{c1::fosfolipid bilayer (çift tabaka)}}'dır ve aralarında protein ile kolesterol yer alır;Histoloji - Hücre - Hücre Zarı
Hücre zarının seçici geçirgen olması nedeniyle {{c1::protein yapılı maddeler ve iyonlar}} zarı geçemez;Histoloji - Hücre - Hücre Zarı
Fosfolipid moleküllerinin hidrofilik kısmı {{c1::fosfat ve gliserol}} içeren polar baştır;Histoloji - Hücre - Hücre Zarı
Hücre zarının dış yaprağı {{c1::ekstraselüler yaprak}}, iç yaprağı {{c1::protoplazmik yaprak}} adını alır;Histoloji - Hücre - Hücre Zarı
Kolesterol artışı membran akışkanlığını {{c1::azaltır}}, yağ asitlerinin doymamış olması akışkanlığı {{c1::arttırır}};Histoloji - Hücre - Hücre Zarı
Hücre zarında {{c1::kolesterol esterleri ve trigliseritler}} bulunmaz;Histoloji - Hücre - Hücre Zarı
Hücre zarlarındaki en sık fosfolipid {{c1::Fosfotidil Kolin (lesitin)}}'dir;Histoloji - Hücre - Hücre Zarı
Apoptotik süreçte hücre zarının iç yaprağından dış yaprağa eksternalize olan fosfolipid {{c1::fosfotidil serin}}'dir;Histoloji - Hücre - Hücre Zarı
Fosfolipid molekülleri arasında bulunan integral membran proteinleri arasından zarı baştan başa geçenlere {{c1::transmembran proteinleri}} adı verilir;Histoloji - Hücre - Hücre Zarı
Hücre zarının biyokimyasal belirteci olarak kullanılan zar proteini {{c1::Na-K ATPaz}}'dır;Histoloji - Hücre - Hücre Zarı
Hücrenin dış yüzünde bulunan glikolipid ve glikoprotein moleküllerinden oluşan yapıya {{c1::glikokaliks (hücre örtüsü)}} adı verilir;Histoloji - Hücre - Hücre Zarı
Hücre zarında glikosfingolipid ve kolesterolden zengin, sinyal platformu görevi gören bölgelere {{c1::lipid raft}} adı verilir;Histoloji - Hücre - Hücre Zarı
Planar lipid raftta bulunan ve moleküler marker olarak kabul edilen protein {{c1::flotillin}}'dir;Histoloji - Hücre - Hücre Zarı
Kaveolar lipid raftta izlenen protein {{c1::kaveolin (caveolin)}}'dir;Histoloji - Hücre - Hücre Zarı
Zarsız hücre içi yapılar {{c1::proteozom, ribozom, sentrozom, inklüzyonlar ve hücre iskeleti elemanları}}'dır;Histoloji - Hücre - Organeller
Çift katmanlı zar yapısına sahip organeller {{c1::çekirdek}} ve {{c1::mitokondriyon}}'dur;Histoloji - Hücre - Organeller
Çekirdek bölümleri {{c1::çekirdek zarı, kromatin, çekirdekçik ve nükleoplazma}}'dır;Histoloji - Hücre - Çekirdek
Dış ve iç çekirdek zarı arasındaki boşluğa {{c1::perinükleer sisternal boşluk}} adı verilir;Histoloji - Hücre - Çekirdek
İki çekirdek zarının devamlılık gösterdiği yerlerdeki özel kanal oluşumlarına {{c1::nükleer por kompleksi}} adı verilir;Histoloji - Hücre - Çekirdek
Çekirdek zarının dış yaprağı {{c1::granüllü endoplazma retikulumu}} ile devam eder;Histoloji - Hücre - Çekirdek
Çekirdek zarının iç yaprağının altındaki ara filamanlardan oluşan yapıya {{c1::nükleer (fibröz) lamina}} adı verilir;Histoloji - Hücre - Çekirdek
Nükleer laminada genel yapıyı oluşturan proteinler {{c1::Lamin A ve Lamin C}}'dir;Histoloji - Hücre - Çekirdek
Nükleer laminada Lamin A-C ile iç çekirdek membranını birbirine bağlayan protein {{c1::Lamin B}}'dir;Histoloji - Hücre - Çekirdek
Membranı 8 kez geçen lamin B reseptörü {{c1::Emerin}}'dir;Histoloji - Hücre - Çekirdek
Lamin A'yı Lamin B reseptörüne (LBR'ye) bağlayan protein {{c1::Nurim}}'dir;Histoloji - Hücre - Çekirdek
Nükleer lamina hastalıklarına {{c1::laminopati}} adı verilir, örnek hastalıklar {{c1::Emery-Dreifuss musküler distrofisi}} ve {{c1::Charcot-Marie-Tooth tip 2}}'dir;Histoloji - Hücre - Çekirdek
Nükleer por kompleksinde yer alan proteinlere {{c1::nükleoporin (Nup)}} adı verilir;Histoloji - Hücre - Çekirdek
Nükleer por kompleksinden {{c1::40-60 kDa}} büyüklüğündeki moleküller geçebilir;Histoloji - Hücre - Çekirdek
Çekirdeğe molekül alınmasında {{c1::importin}}, dışarı verilmesinde {{c1::eksportin}} proteinleri görev alır;Histoloji - Hücre - Çekirdek
Nükleozom; DNA'nın {{c1::8 histon proteini (octamer)}} etrafına sarılmasıyla oluşur;Histoloji - Hücre - Kromatin
Spermatozoonda histon proteinlerinin yerinde {{c1::protaminler}} bulunur ve daha sıkı paketlenme sağlar;Histoloji - Hücre - Kromatin
Kromatinin kromozoma dönüşümünde görev alan protein {{c1::kondensin (condensin)}}'dir;Histoloji - Hücre - Kromatin
Normal insan kromozom sayısı {{c1::46, XY ya da 46, XX}}'dir;Histoloji - Hücre - Kromatin
Kromozomun orta bölümüne {{c1::sentromer}}, uç bölümüne {{c1::telomer}} denir;Histoloji - Hücre - Kromatin
Telomer bölgelerinin tamirini yapan enzim {{c1::telomeraz}}'dır; özellikle {{c1::kanser hücrelerinde ve kök hücrelerde}} bulunur;Histoloji - Hücre - Kromatin
Transkripsiyonun aktif olduğu açık kromatin bölümlerine {{c1::ökromatin}}, inaktif sıkı paketli bölümlerine {{c1::heterokromatin}} denir;Histoloji - Hücre - Kromatin
Çekirdekçik (nükleolus) {{c1::ribozomal RNA (rRNA)}} sentez yeridir;Histoloji - Hücre - Çekirdekçik
Çekirdekçikte bulunan, p53'e bağlanan ve malign hücrelerde düzeyi yüksek olan protein {{c1::nükleostemin}}'dir;Histoloji - Hücre - Çekirdekçik
Çekirdekçik organize edici bölge, profazda {{c1::çekirdekçiğin kaybolmasından}} ve telofazda {{c1::yeniden oluşumundan}} sorumludur;Histoloji - Hücre - Çekirdekçik
GER'in (granüllü endoplazma retikulumu) alternatif adı {{c1::ergasitoplazma}}'dır;Histoloji - Hücre - GER
GER'de üretilen proteinler {{c1::hücre zarı proteinleri, lizozomal enzimler ve salgı proteinleri}}'dir;Histoloji - Hücre - GER
GER, ribozomlardan dolayı {{c1::bazofilik (mavi)}} boyanır;Histoloji - Hücre - GER
Omurilik ön boynuz motor nöronları gibi sentez gücü yüksek hücrelerde GER'lerin odaklar halinde yoğun boyanmasına {{c1::Nissl cismi (taneciği)}} adı verilir;Histoloji - Hücre - GER
GER membranında sentezin başlaması için translasyonu durduran yapı {{c1::sinyal tanıma partikülü (SRP)}}'dür;Histoloji - Hücre - GER Protein Sentezi
GER lümeninde sinyal peptidini kesen enzim {{c1::sinyal peptidaz}}'dır;Histoloji - Hücre - GER Protein Sentezi
GER'de posttranslasyonel modifikasyonlar {{c1::glikozilasyon, disülfit bağı oluşumu ve iç hidrojen bağı oluşumu}}'dur;Histoloji - Hücre - GER
Golgi cisminin en önemli görevi {{c1::glikozilasyon}} (glikoprotein ve proteoglikanların karbonhidrat kısımlarının kimyasal modifikasyonu)'dur;Histoloji - Hücre - Golgi
Golgi cismi {{c1::H-E ile boyanmaz}}, {{c1::ağır metal çöktürme}} yöntemiyle incelenir;Histoloji - Hücre - Golgi
GER'den Golgi'ye giden keseler {{c1::COP II}} ile, tersi hareket ve Golgi içi taşımada {{c1::COP I}} ile kaplanır;Histoloji - Hücre - Golgi
Golgi vezikül trafiğinde görev alan GTP bağlayan protein {{c1::ARF (ADP ribosylation factor)}}'dir;Histoloji - Hücre - Golgi
ARF'yi yani vezikül trafiğini baskılayan mantar ürünü antiviral madde {{c1::Brefeldin A}}'dır;Histoloji - Hücre - Golgi
GER'den gelen keseler Golgi'nin {{c1::cis (konveks)}} yüzünden girer, {{c1::trans (konkav)}} yüzünden çıkar;Histoloji - Hücre - Golgi
Yıkılacak bir proteine ubiquitin bağlandıktan sonra hedef proteini yıkan yapı {{c1::26S proteazom}}'dur;Histoloji - Hücre - Proteazom
26S proteazom; {{c1::20S katalitik merkez}} ve {{c1::iki adet 19S düzenleyici bölüm}}'den oluşur;Histoloji - Hücre - Proteazom
Düz ER (granülsüz ER) hücre içi kalsiyumu kontrol eder ve depolar, kaslardaki adı {{c1::sarkoplazmik retikulum}}'dur;Histoloji - Hücre - Düz ER
Düz ER, suda çözünmeyen kimyasalların metabolizmasında {{c1::Sitokrom P-450}} enzimleriyle ilişkilidir;Histoloji - Hücre - Düz ER
Mitokondriyon {{c1::maternal}} kalıtılan organeldir;Histoloji - Hücre - Mitokondriyon
Mitokondriyon'un endosimbiyotik teoriye göre kökeni {{c1::aerobik prokaryot (eubakteri)}}'dir;Histoloji - Hücre - Mitokondriyon
Mitokondriyon iç zarının girint-çıkıntılarına {{c1::krista}} adı verilir;Histoloji - Hücre - Mitokondriyon
İki mitokondriyon zarı arasına {{c1::zarlar arası mesafe}}, iç zarın içindeki bölüme {{c1::matriks}} adı verilir;Histoloji - Hücre - Mitokondriyon
Mitokondriyon matriksinde {{c1::DNA, RNA, ribozomlar ve kalsiyum granülleri}} bulunur;Histoloji - Hücre - Mitokondriyon
Mitokondriyon iç zarında karakteristik fosfolipid {{c1::kardiolipin}}'dir;Histoloji - Hücre - Mitokondriyon
Uzun zincirli yağ asitlerinin mitokondriyon membranından geçişini sağlayan molekül {{c1::karnitin}}'dir;Histoloji - Hücre - Mitokondriyon
Mitokondriyon dış zarındaki delik yapan integral membran proteini {{c1::mitokondriyal porin (voltaj kapılı anyon kanalı)}}'dir; {{c1::5 kDa}}'dan küçük moleküller geçer;Histoloji - Hücre - Mitokondriyon
Mitokondriyon'un biyokimyasal işaretleyicisi {{c1::glutamat dehidrojenaz}}'dır;Histoloji - Hücre - Mitokondriyon
Mitokondriyon dış zarından protein geçişini sağlayan kompleks {{c1::TOM (translocase of the outer mitochondrial membrane)}}'dir;Histoloji - Hücre - Mitokondriyon
Mitokondriyon iç zarından protein geçişini sağlayan kompleks {{c1::TIM (translocase of the inner mitochondrial membrane)}}'dir;Histoloji - Hücre - Mitokondriyon
Mitokondriyon bölünmesine (fission) aracılık eden organel {{c1::granülsüz endoplazma retikulumu}}'dur;Histoloji - Hücre - Mitokondriyon
Mitokondriyon bölünmesinde görev alan proteinler {{c1::dynamin}} ve {{c1::DRP (dynamin-ilişkili protein)}}'dir;Histoloji - Hücre - Mitokondriyon
Mitokondriyon kaynaşmasına {{c1::füzyon}} adı verilir;Histoloji - Hücre - Mitokondriyon
ATP sentezinde zarlar arası mesafedeki hidrojen iyonunun matrikse alınması ve ATP sentezlenmesi olayına {{c1::kemiosmotik eşleme}} adı verilir;Histoloji - Hücre - Mitokondriyon
Mitokondriyal gen defektine bağlı ATP sentez yetersizliği hastalığı {{c1::MERRF (myoclonic epilepsy with ragged red fibers)}}'tır;Histoloji - Hücre - Mitokondriyon
Sitoplazmada Sitokrom-C salınması {{c1::kaspaz 9}} ile apoptozu uyarır;Histoloji - Hücre - Mitokondriyon
Lizozomlar {{c1::asit hidrolaz}} sınıfından enzimler (proteaz, nükleaz, glikozidaz, lipaz, fosfolipaz) içerir;Histoloji - Hücre - Lizozom
Sindireceği yapıyla henüz birleşmemiş lizozoma {{c1::primer lizozom}}, birleşmiş olanına {{c1::sekonder lizozom (heterofagozom)}} denir;Histoloji - Hücre - Lizozom
Lizozomal enzimlerin Golgi'nin cis yüzünde eklenen işaretleyici grubu {{c1::mannoz-6-fosfat (M6P)}}'tır;Histoloji - Hücre - Lizozom
Lizozomal enzimlerin trans Golgi zarındaki transmembran reseptörü {{c1::M6P reseptörü}}'dür; bu reseptörün bağlanma defektinde {{c1::İnklüzyon (I-hücresi) hastalığı}} izlenir;Histoloji - Hücre - Lizozom
Lizozom oluşumunda klathrin proteinine bağlanan, kese oluşumunu başlatan protein {{c1::adaptin}}'dir;Histoloji - Hücre - Lizozom
Kesenin hücre zarından boğumlanarak ayrılmasını sağlayan GTPaz {{c1::dynamin}}'dir;Histoloji - Hücre - Lizozom
Makrootofajide ortadan kaldırılacak organel {{c1::endoplazma retikulumu}} ile çevrelenerek {{c1::otofagozom}} adını alır;Histoloji - Hücre - Otofaji
Otofajiyi baskılayan sinyal molekülü {{c1::mTOR (mammalian target of rapamycin)}}'dur;Histoloji - Hücre - Otofaji
Tamamen sindirilemeden kalan ve tek zar ile çevrilmiş maddelere {{c1::artık (rezidüel) cisimler}} adı verilir; örnek {{c1::lipofuscin}}'dir;Histoloji - Hücre - Otofaji
Peroksizomlar özellikle {{c1::karaciğer ve böbrek}} hücrelerinde yoğundur;Histoloji - Hücre - Peroksizom
Peroksizomlar {{c1::çok uzun zincirli yağ asitlerinin beta-oksidasyonu}}'ndan sorumludur;Histoloji - Hücre - Peroksizom
Peroksizomlar {{c1::dallı zincirli yağ asitlerinin alfa-oksidasyonu}}'nu yapar;Histoloji - Hücre - Peroksizom
Peroksizomun proteinlerine {{c1::peroksin}} adı verilir;Histoloji - Hücre - Peroksizom
Mikrotübüller alfa ve beta tubulin proteinlerinin polimerizasyonuyla oluşan {{c1::25 nm}} kalınlığında ve lümenli yapılardır;Histoloji - Hücre - Hücre İskeleti
Tek bir tubulin protofilaman zinciri adı verilen bir MT duvarını genelde {{c1::13}} protofilaman döşer;Histoloji - Hücre - Hücre İskeleti
Mikrotübüllerin dinamik instabilite modeli; polimerizasyon ve depolimerizasyonun {{c1::artı (+) uçtan}} sürekli gerçekleşmesidir;Histoloji - Hücre - Hücre İskeleti
Mikrotübül polimerizasyonu için gerekli iyonlar {{c1::GTP, Mg+2 ve az düzeyde Ca+2}}'dir;Histoloji - Hücre - Hücre İskeleti
Mikrotübüllerde anterograd (+uca) taşımayı yapan motor protein {{c1::kinezin}}, retrograd (-uca) taşıyıcı {{c1::sitoplazmik dynein}}'dir;Histoloji - Hücre - Hücre İskeleti
Mikrotübül polimerizasyonunu engelleyen ilaçlar {{c1::kolşisin, vinka alkaloidleri (vinkristin, vinblastin) ve nokodazol}}'dür;Histoloji - Hücre - Hücre İskeleti
Mikrotübülleri stabilize eden (polimerizasyonu destekleyen) ilaç {{c1::paklitaksel (Taxol)}}'dır;Histoloji - Hücre - Hücre İskeleti
Solunum yolu ve tuba uterina siliyalarındaki aksonem mikrotübül düzenlenimi {{c1::kenarlarda 9 çift, ortada 1 çift (9+2)}}'dir;Histoloji - Hücre - Silya
Silya aksonemdeki dynein proteini {{c1::bir mikrotübül çiftinin diğeri üzerinden kaymasını}} sağlar;Histoloji - Hücre - Silya
Silya aksonemdeki nexin proteini {{c1::mikrotübül çiftlerini birbirine bağlar}};Histoloji - Hücre - Silya
Silya aksonemdeki tektin proteini {{c1::aksonem yapısının oluşmasında kalıp görevi}} görür;Histoloji - Hücre - Silya
Otozomal resesif geçişli, aksonemdeki dynein yetersizliğiyle karakterize hastalık {{c1::Kartagener sendromu}}'dur;Histoloji - Hücre - Silya
Sentriol ve bazal cisimlerde mikrotübül düzenlenimi {{c1::9 adet üçlü mikrotübül (kenarlarda 9x3)}}'dür;Histoloji - Hücre - Hücre İskeleti
Nodal silyumun görevi {{c1::embriyonik sağ-sol asimetrisinin oluşmasında}} rol almaktır; mikrotübül düzenlenimi {{c1::9+0}}'dır;Histoloji - Hücre - Silya
Primer silyumun mikrotübül düzenlenimi {{c1::9+0}}'dır ve {{c1::hareketsiz}} olup kemo-, osmo-, mekanoreseptör görevi yapar;Histoloji - Hücre - Silya
Ara (intermediyer) filamanların kalınlığı {{c1::10-15 nm}}'dir;Histoloji - Hücre - Hücre İskeleti
Mezenkimal kökenli hücrelerde bulunan ara filaman {{c1::vimentin}}'dir;Histoloji - Hücre - Hücre İskeleti
İskelet kası ve düz kasta bulunan ara filaman {{c1::desmin}}'dir;Histoloji - Hücre - Hücre İskeleti
Astrositler ve Schwann hücrelerinde bulunan ara filaman {{c1::Gliyal Fibrili Asidik Protein (GFAP)}}'dir;Histoloji - Hücre - Hücre İskeleti
Periferik sinir sistemindeki nöronlarda bulunan ara filaman {{c1::periferin}}'dir;Histoloji - Hücre - Hücre İskeleti
Akson ve dendritlerdeki ara filaman {{c1::nörofilaman (NF-L, NF-M, NF-H)}}'dır;Histoloji - Hücre - Hücre İskeleti
Nöral kök hücreler ve kasta bulunan ara filaman {{c1::nestin}}'dir;Histoloji - Hücre - Hücre İskeleti
Çekirdek iç zarında bulunan ara filamanlar {{c1::laminler (A, B, C)}}'dir;Histoloji - Hücre - Hücre İskeleti
Göz lens liflerinde bulunan ara filamanlar {{c1::phakinin ve filesin}}'dir;Histoloji - Hücre - Hücre İskeleti
Tipik mikrofilaman örneği olan F-aktinin kalınlığı {{c1::7 nm}}'dir;Histoloji - Hücre - Hücre İskeleti
Aktinin artı (+) uca polimerize olurken eksi (-) uçtan depolimerizasyonu sonucu boyunu korumasına {{c1::treadmilling (koşu bandı)}} adı verilir;Histoloji - Hücre - Hücre İskeleti
Aktin polimerizasyonunda görev alan protein {{c1::formin}}'dir;Histoloji - Hücre - Hücre İskeleti
Aktin polimerizasyonunu engelleyen mantar zehiri {{c1::sitokalazin}}'dir;Histoloji - Hücre - Hücre İskeleti
Aktinin depolimerizasyonunu engelleyen mantar ürünü {{c1::phalloidin}}'dir;Histoloji - Hücre - Hücre İskeleti
Aktin demetleyici (bundling) proteinler {{c1::fascin, fimbrin ve espin}}'dir (mikrovilluslarda izlenir);Histoloji - Hücre - Hücre İskeleti
Hücre döngüsünün en uzun aşaması {{c1::G1}}'dir;Histoloji - Hücre - Hücre Döngüsü
G0 aşamasında bulunan hücreler {{c1::nöronlar, iskelet kası ve kalp kası}}'dır;Histoloji - Hücre - Hücre Döngüsü
G1-S geçişindeki en önemli kontrol noktası {{c1::kısıtlama (restriction) kontrol noktası}}'dır;Histoloji - Hücre - Hücre Döngüsü
S fazında DNA miktarı {{c1::iki katına}} çıkar, ancak ploidi {{c1::değişmez (2n kalır)}};Histoloji - Hücre - Hücre Döngüsü
Sentriollerin kendisini eşlemesi {{c1::S aşamasında}} izlenir;Histoloji - Hücre - Hücre Döngüsü
G2 aşaması {{c1::mikrotübül sentezinin arttığı}} ve mitoz için enerjinin depolandığı aşamadır;Histoloji - Hücre - Hücre Döngüsü
Mitoz profazda çekirdek zarı erimesinde görev alan protein {{c1::lamin (fosforilasyonu)}}'dir;Histoloji - Hücre - Mitoz
Mitoz metafazında kromozomların ekvator düzlemindeki dizilimine {{c1::metafaz plağı}} adı verilir;Histoloji - Hücre - Mitoz
Kinetokor mikrotübüller {{c1::kromozomların kinetokor bölgelerine tutunarak}} onları ekvator düzleminde tutar;Histoloji - Hücre - Mitoz
Kardeş kromatidleri birbirine tutturan protein {{c1::cohesin}}'dir;Histoloji - Hücre - Mitoz
Mitoz telofazda sitoplazmayı bölen kasılma halkasındaki proteinler {{c1::aktin-miyozin}}'dir;Histoloji - Hücre - Mitoz
Mayoz bölünmede birincisine {{c1::azalma (reduction)}}, ikincisine {{c1::eşit (equational) bölünme}} denir;Histoloji - Hücre - Mayoz
Crossing over (gen değiş tokuşu) mayozun {{c1::profaz I-pakiten}} aşamasında gerçekleşir;Histoloji - Hücre - Mayoz
Primer oositin bekleme (duraksaması) aşaması mayozun {{c1::diploten}} aşamasıdır;Histoloji - Hücre - Mayoz
Apoptozda hücre zarı {{c1::tomurcuklanır}} ve {{c1::fosfotidil serin eksternalize}} olur, nekrozda ise {{c1::zarın hasarlanması}} izlenir;Histoloji - Hücre - Apoptoz-Nekroz
Apoptozda inflamasyon {{c1::izlenmez (oluşmaz)}}, nekrozda ise {{c1::izlenir}};Histoloji - Hücre - Apoptoz-Nekroz
Apoptozda hücre {{c1::büzüşürken}} nekrozda hücre {{c1::şişer}};Histoloji - Hücre - Apoptoz-Nekroz
Hücre dışı uyarılarla başlayan apoptoz yolağına {{c1::ekstrensek yolak}}, hücre içi protein aktivasyonuyla başlayana {{c1::intrensek yolak}} adı verilir;Histoloji - Hücre - Apoptoz
Hücre yüzeyinde ölüm bölgelerinin aktivasyonuyla başlayan apoptoz yolağı {{c1::ekstrensek (death domain) yolak}}'tır;Histoloji - Hücre - Apoptoz
İnce barsaklardaki mikrovilluslara {{c1::çizgili kenar}}, böbrek tübüllerindekine {{c1::fırçamsı kenar}} adı verilir;Histoloji - Hücre - Yüzey Farklanmaları
Mikrovillus içinde aktini hücre zarına bağlayan protein {{c1::miyozin-I}}'dir;Histoloji - Hücre - Yüzey Farklanmaları
Stereosilyumda aktini hücre zarına bağlayan protein miyozin-I değil {{c1::ezrin}}'dir;Histoloji - Hücre - Yüzey Farklanmaları
Epididimis ve duktus deferens proksimalindeki uzun ve dallı, hareketsiz yüzey farklanmasına {{c1::stereosilyum}} adı verilir;Histoloji - Hücre - Yüzey Farklanmaları
Ca++ bağımlı, aynı tür hücreleri birbirine bağlayan adezyon molekülü {{c1::cadherin}}'dir;Histoloji - Hücre - Hücre Bağlantıları
Ca++ bağımlı, farklı tür hücreleri birbirine bağlayan adezyon molekülü {{c1::selectin}}'dir;Histoloji - Hücre - Hücre Bağlantıları
P-(platelet), L-(lökosit) ve E-(endotel) olarak türlenen adezyon molekülü {{c1::selektin}}'dir;Histoloji - Hücre - Hücre Bağlantıları
Hücre dışı matriksle ilişkide en önemli Ca++ bağımsız adezyon molekülü {{c1::integrin}}'dir;Histoloji - Hücre - Hücre Bağlantıları
Lökosit diapedezinde lökosit membranındaki integrin, endotel membranındaki {{c1::CAM (hücre adezyon molekülü)}} ile ilişkiye girer;Histoloji - Hücre - Hücre Bağlantıları
Lökosit diapedezinin birinci adımı {{c1::selektin-selektin}}, ikinci adımı {{c1::integrin-CAM}} ilişkisidir;Histoloji - Hücre - Hücre Bağlantıları
Epitel hücrelerini birbirine apikal bölgede sıkıca bağlayan, paraselüler geçişi kontrol eden bağlantıya {{c1::zonula occludens (sıkı bağlantı)}} adı verilir;Histoloji - Hücre - Hücre Bağlantıları
Zonula occludens'in önemli transmembran proteinleri {{c1::occludin}} ve {{c1::claudin}}'dir;Histoloji - Hücre - Hücre Bağlantıları
Zonula occludens hücre içinde {{c1::ZO (1,2,3)}} proteinleri aracılığıyla {{c1::aktin filamanları}} ile ilişkilidir;Histoloji - Hücre - Hücre Bağlantıları
Üç hücreli temas noktalarındaki sıkı bağlantıda bulunan protein {{c1::tricellulin}}'dir;Histoloji - Hücre - Hücre Bağlantıları
Zonula adherens hücre içinde {{c1::aktin}} ile, macula adherens (desmozom) ise {{c1::ara filamanlar}} ile ilişkilidir;Histoloji - Hücre - Hücre Bağlantıları
Desmozom plak yapısında bulunan temel proteinler {{c1::desmoplakin, plakoglobin ve plakofilin}}'dir;Histoloji - Hücre - Hücre Bağlantıları
Desmozomda kaderin ailesi üyeleri {{c1::desmocollin}} ve {{c1::desmoglein}}'dir;Histoloji - Hücre - Hücre Bağlantıları
Hemidesmozom hücre içinde {{c1::ara filamanlar}} ile, fokal adezyon ise {{c1::aktin}} ile ilişkilidir;Histoloji - Hücre - Hücre Bağlantıları
Gap junction (nexus) proteinleri 6 adet {{c1::connexin}}'in oluşturduğu {{c1::connexon}}'lardan meydana gelir;Histoloji - Hücre - Hücre Bağlantıları
Cx-26 mutasyonu {{c1::konjenital sağırlığa}} yol açar;Histoloji - Hücre - Hücre Bağlantıları
Gap junction {{c1::1-2 nm}}'ye kadar moleküllerin (Ca, cAMP gibi) hücreden hücreye geçişini sağlar;Histoloji - Hücre - Hücre Bağlantıları
Reseptör aracılı endositozda vezikül oluşumunu başlatan protein {{c1::adaptin}}'dir ve buna {{c1::klathrin}} bağlanır;Histoloji - Hücre - Endositoz
Genel membran boğumlandırıcı protein {{c1::dynamin}}'dir;Histoloji - Hücre - Endositoz
Fagositoz {{c1::klathrin-bağımsız}} ama {{c1::aktin-bağımlı}} endositozdur;Histoloji - Hücre - Endositoz
Dört temel doku {{c1::epitel, bağ, kas ve sinir}} dokusudur;Histoloji - Dokular - Genel
Bir organın asıl fonksiyonunu yapan bölümüne {{c1::parankima}}, destek yapılarına {{c1::stroma}} adı verilir;Histoloji - Dokular - Genel
Epitel dokusu {{c1::damarsız}} olup bazal membran üzerinde yerleşmiştir;Histoloji - Dokular - Epitel
Mesane epiteline {{c1::değişici epitel (üroepitel)}} adı verilir; apikal yüzünde {{c1::krusta}} adlı filaman toplanmaları izlenir;Histoloji - Dokular - Epitel
Epitel hücreleri embriyolojik olarak {{c1::her 3 germ yaprağından}} köken alabilir;Histoloji - Dokular - Epitel
Epitel özelliği gösterip apikal yüzeyleri olmayan hücre topluluklarına {{c1::epiteloid doku}} adı verilir;Histoloji - Dokular - Epitel
Bazal membranın ışık mikroskobik karşılığı {{c1::bazal membran}}, elektron mikroskobik karşılığı {{c1::bazal lamina (lamina densa)}}'dır;Histoloji - Dokular - Bazal Membran
Bazal laminanın temel proteinleri {{c1::laminin, fibronektin, tip IV kollajen, heparan sülfat proteoglikanları ve entaktin/nidogen}}'dir;Histoloji - Dokular - Bazal Membran
Bazal laminada en yaygın heparan sülfat proteoglikanı {{c1::perlecan}}'dır;Histoloji - Dokular - Bazal Membran
Retiküler laminada bulunan kollajen tipi {{c1::tip III (retiküler lifler)}}'tür;Histoloji - Dokular - Bazal Membran
Kas, yağ ve Schwann hücrelerindeki bazal lamina benzeri yapıya {{c1::eksternal lamina}} adı verilir;Histoloji - Dokular - Bazal Membran
Merokrin salgıda salgı {{c1::kesenin hücre zarıyla birleşmesiyle}} dışarıya verilir; apokrin salgıda {{c1::hücrenin apikal kısmı küçük keseler halinde}} atılır; holokrin salgıda {{c1::hücrenin tamamı salgı içeriğiyle}} atılır;Histoloji - Dokular - Bez Epiteli
Uyarıdan bağımsız salgı üretip hemen salan yolağa {{c1::konstitütif yolak}}, uyarı sonrası depodan salan yolağa {{c1::düzenlenmiş salgı yolağı}} adı verilir;Histoloji - Dokular - Bez Epiteli
Embriyonik bağ dokusu {{c1::mezenkim}} adını alır; diş kökünde de bu yapı izlenir;Histoloji - Dokular - Bağ Dokusu
Göbek kordonunun Wharton jölesi {{c1::mukoz bağ dokusu}} olup {{c1::mezenkimal kök hücrelerden}} zengindir;Histoloji - Dokular - Bağ Dokusu
Tendon hücresi {{c1::tendinosit}}, tendon {{c1::düzenli sıkı bağ dokusu}} örneğidir;Histoloji - Dokular - Bağ Dokusu
Fibroblastlar ara madde bileşenlerini üretirken GER ve Golgi iyi gelişmiş; inaktif halleri {{c1::fibrosit}} adını alır;Histoloji - Dokular - Bağ Dokusu Hücreleri
Hem kas hem fibroblast özelliği taşıyan hücreye {{c1::miyofibroblast}} adı verilir;Histoloji - Dokular - Bağ Dokusu Hücreleri
Makrofajlar yüzeylerinde {{c1::MHC-II}} eksprese eder ve {{c1::Th (CD4+) lenfositlere}} antijen sunar;Histoloji - Dokular - Bağ Dokusu Hücreleri
M1 makrofaj {{c1::pro-inflamatuvar}}, M2 makrofaj {{c1::anti-inflamatuvar}} işlev görür;Histoloji - Dokular - Makrofaj
Karaciğer perisinüzoidal makrofajına {{c1::Kupffer hücresi}}, akciğer alveol makrofajına {{c1::dust hücresi}} adı verilir;Histoloji - Dokular - Makrofaj
Plasentadaki makrofaja {{c1::Hofbauer hücresi}}, MSS'dekine {{c1::mikroglia}} adı verilir;Histoloji - Dokular - Makrofaj
Tüberküloz ve granülomalardaki dev hücreye {{c1::Langhans dev hücresi}} adı verilir;Histoloji - Dokular - Makrofaj
Mast hücreleri kemik iliğindeki {{c1::bazofil ile ortak ata hücrelerinden}} köken alır;Histoloji - Dokular - Mast Hücresi
Mast hücresinin aktivite belirteci {{c1::triptaz (tryptase)}}'dır; bazofillerde izlenmez;Histoloji - Dokular - Mast Hücresi
Mast hücresinde önceden hazırlanıp depolanan mediyatörler {{c1::heparin, histamin, triptaz, chymase, eozinofil kemotaktik faktör}}'tür;Histoloji - Dokular - Mast Hücresi
Mast hücresi ile bazofil karşılaştırmasında mast hücresi {{c1::2-3 kat daha büyük, yuvarlak çekirdekli, bölünebilen, dolaşımda izlenmeyen}}'dir;Histoloji - Dokular - Mast Hücresi
Bağ dokusunda, kapsüllerde ve meninkslerde izlenen triptaz VE chymase pozitif mast hücresi tipi {{c1::yaygın mast hücresi (bağ dokusu tipi)}}'dir;Histoloji - Dokular - Mast Hücresi
Akciğer ve barsak mukozasında izlenen sadece triptaz pozitif mast hücresi tipi {{c1::mukozal mast hücresi}}'dir;Histoloji - Dokular - Mast Hücresi
Plazma hücresi {{c1::B lenfositten}} köken alır ve {{c1::immünglobulin (Ig)}} sentezi yapar;Histoloji - Dokular - Plazma Hücresi
Plazma hücresi çekirdeği {{c1::ekzantrik}} yerleşimli olup heterokromatin-ökromatin alanlarından {{c1::araba tekerine}} benzetilir;Histoloji - Dokular - Plazma Hücresi
Retiküler hücreler {{c1::retikülüm lifleri}} üretir; lenf düğümü, dalak ve timusta yer alır (timustakiler retiküler lif yapmaz);Histoloji - Dokular - Retiküler Hücre
Telopod adlı ince uzantıları olan, doku bütünlüğünü sağladığı düşünülen hücreye {{c1::telosit}} adı verilir;Histoloji - Dokular - Bağ Dokusu Hücreleri
Kollajenin en çok içerdiği aminoasit {{c1::glisin}}'dir; yapısında ayrıca prolin, hidroksiprolin ve hidroksilizin bulunur;Histoloji - Dokular - Kollajen
C vitamini eksikliğinin kollajen sentezini bozmasının nedeni {{c1::lizil ve prolil hidroksilaz için kofaktör}} olmasıdır;Histoloji - Dokular - Kollajen
Hiperelastik deri ve çok hareketli eklemlerle seyreden, defektif kollajen hastalığı {{c1::Ehlers-Danlos sendromu}}'dur;Histoloji - Dokular - Kollajen
Tip I kollajen {{c1::kemik, tendon, dentin ve deri}}'de bulunur;Histoloji - Dokular - Kollajen
Tip II kollajen {{c1::hyalin ve elastik kıkırdakta}} bulunur;Histoloji - Dokular - Kollajen
Tip III kollajen {{c1::retiküler lifler}} olarak da bilinir; {{c1::arjirofilik ve PAS pozitif}} boyanır;Histoloji - Dokular - Kollajen
Tip IV kollajen {{c1::bazal laminanın}} yapısındadır ve demetler yapmaz;Histoloji - Dokular - Kollajen
Tip VII kollajen {{c1::kollajen tellerini bazal laminaya bağlar}};Histoloji - Dokular - Kollajen
Elastik liflere karakteristik aminoasitler {{c1::desmozin}} ve {{c1::isodesmozin}}'dir;Histoloji - Dokular - Elastik Lifler
İmmatür elastik liflerin (tropoelastin) olgunlaşması ekstraselüler bölgedeki {{c1::fibrillin}}'e bağlanarak sağlanır;Histoloji - Dokular - Elastik Lifler
Fibrillin gen mutasyonunda otozomal dominant geçişli {{c1::Marfan Sendromu}} izlenir;Histoloji - Dokular - Elastik Lifler
Elastik lifler {{c1::orsein}} ile boyanır;Histoloji - Dokular - Elastik Lifler
Ekstraselüler matriksin en yoğun ara madde bileşeni {{c1::glikozaminoglikanlar (GAG)}}'dır;Histoloji - Dokular - Ara Madde
Sülfat içermeyen, posttranslasyonel modifikasyonla elde edilmeyen, glikokaliks enzimleri tarafından yapılan GAG {{c1::hyaluronan (hyalüronik asit)}}'dir;Histoloji - Dokular - Ara Madde
Kıkırdak proteoglikanı {{c1::aggrecan}}'dır; lenfosit ve embriyonel bağ dokusundaki transmembran proteoglikan {{c1::syndecan}}'dır;Histoloji - Dokular - Ara Madde
Bağ dokusunun en yoğun glikoproteini {{c1::fibronektin}}'dir;Histoloji - Dokular - Ara Madde
Bazal lamina ve eksternal laminada hücre-bağ dokusu bağlantısı yapan glikoprotein {{c1::laminin}}'dir;Histoloji - Dokular - Ara Madde
Bazal laminaya spesifik olan, laminin ve tip IV kollajene bağlanan glikoprotein {{c1::entaktin/nidojen}}'dir;Histoloji - Dokular - Ara Madde
Adipositlerin oluşturduğu yağ dokusu {{c1::kahverengi}} ve {{c1::beyaz}} olmak üzere iki tiptir;Histoloji - Dokular - Yağ Dokusu
Kahverengi yağ dokusundaki termojeneze özgü mitokondriyal iç zar proteini {{c1::thermogenin (UCP1)}}'dir;Histoloji - Dokular - Yağ Dokusu
Kahverengi yağ dokusunun metabolik aktivitesi {{c1::norepinefrin}} tarafından düzenlenir;Histoloji - Dokular - Yağ Dokusu
Beyaz yağ adipositi {{c1::uniloküler}}, kahverengi yağ adipositi {{c1::multiloküler}} lipid inklüzyonu içerir;Histoloji - Dokular - Yağ Dokusu
Beyaz yağ dokusunun öncülü {{c1::perivasküler mezenkimal kök hücreler}}, kahverengi yağ dokusununkiler {{c1::iskelet myojenik progenitör hücreler}}'dir;Histoloji - Dokular - Yağ Dokusu
Subkutanöz yağ dokusuna {{c1::panniculus adiposus}} adı verilir;Histoloji - Dokular - Yağ Dokusu
Hyalin kıkırdağın dominant kollajen tipi {{c1::tip II kollajen}}'dir;Histoloji - Dokular - Kıkırdak
Hyalin kıkırdakta hücreler {{c1::lakuna}} adlı boşluklara oturur; komşu kondroblast gruplarına {{c1::izogen grup}} adı verilir;Histoloji - Dokular - Kıkırdak
Kıkırdak hücrelerinin hemen etrafındaki tip VI kollajen zengin bölgeye {{c1::kapsüler (periselüler) matriks}} adı verilir;Histoloji - Dokular - Kıkırdak
Eklem kıkırdağı ve epifiz plakları {{c1::perikondriyuma sahip değildir}};Histoloji - Dokular - Kıkırdak
Elastik kıkırdak yaşlanmayla {{c1::kalsifiye olmaz}}; hyalin kıkırdaktan ayrılan bu özelliğiyle dikkat çeker;Histoloji - Dokular - Kıkırdak
Fibrokartilajın diğer kıkırdaklardan farkı {{c1::perikondriyumunun olmaması}} ve diğerlerine göre {{c1::daha asidofilik boyanması}}'dır;Histoloji - Dokular - Kıkırdak
Diskus intervertebralis, simfizis pubis, TME ve sternoklavikular eklemde izlenen kıkırdak tipi {{c1::fibrokartilaj}}'dır;Histoloji - Dokular - Kıkırdak
Kemiğin yapısal birimi {{c1::osteon (havers sistemi)}}'dur;Histoloji - Dokular - Kemik
Osteonun dış sınırındaki kollajenden zengin tabakaya {{c1::sement tabakası (çizgisi)}} adı verilir;Histoloji - Dokular - Kemik
Osteonları birbirlerine bağlayan kanallar {{c1::Volkmann (perfore eden) kanallar}}'dır; kan damarlarının geçtiği osteon kanalları {{c1::Havers kanalları}}'dır;Histoloji - Dokular - Kemik
Remodelingde yıkılan osteonlardan kalan lamel kalıntılarına {{c1::intertisiyel lamel}} adı verilir;Histoloji - Dokular - Kemik
Periosteumu dış dairesel lamellere tutturan kollajen liflere {{c1::Sharpey lifleri (perfore eden lifler)}} adı verilir;Histoloji - Dokular - Kemik
Kemik matriksinin %35'i {{c1::organik}} (tip I kollajen ağırlıklı), %65'i {{c1::inorganik}} (hidroksiapatit) bileşenden oluşur;Histoloji - Dokular - Kemik
Kalsifiye olmamış kemiğe {{c1::osteoid}} adı verilir;Histoloji - Dokular - Kemik
Kemik matriksindeki kalsifikasyona katılan proteinler {{c1::osteopontin, osteokalsin ve osteonektin}}'dir;Histoloji - Dokular - Kemik
Osteoprogenitör hücrelerin osteoblastlara dönüşmesini sağlayan transkripsiyon faktörü {{c1::Cbfa 1}}'dir;Histoloji - Dokular - Kemik
Kemikte ara maddeyi sentezleyen hücreler yalnızca {{c1::osteoblastlar}}'dır (kıkırdakta kondroblast ve kondrosit yapar);Histoloji - Dokular - Kemik
Osteoblastlarda matriks kalsifikasyonu için gerekli enzim {{c1::alkalen fosfataz}}'dır;Histoloji - Dokular - Kemik
Osteoblast aktivitesinin klinik belirteçleri {{c1::osteokalsin}} ve {{c1::alkalen fosfataz}}'dır;Histoloji - Dokular - Kemik
Osteositlerin birbirleriyle bağ dokusuyla kurduğu bağlantılara {{c1::hemichannel (yarım kanal)}} adı verilir;Histoloji - Dokular - Kemik
Osteosit biyokimyasal belirteçleri {{c1::dentin matriks protein-1, podoplanin, sklerostin ve FGF-23}}'tür;Histoloji - Dokular - Kemik
Osteoklastlar {{c1::monosit-makrofaj kökenli}} çok nükleuslu hücrelerdir ve kemik hücrelerinin {{c1::%1}}'ini oluşturur;Histoloji - Dokular - Kemik
Osteoklastların kemik yıkım enzimleri {{c1::cathepsin-K, asit fosfataz ve kollajenaz}}'dır;Histoloji - Dokular - Kemik
Osteoklast aktivitesini {{c1::parathormon arttırır}}, {{c1::kalsitonin azaltır}};Histoloji - Dokular - Kemik
Osteoklast aktivite ve diferansiyasyon belirteci {{c1::TRAP (tartarat rezistan asit fosfataz)}}'dir;Histoloji - Dokular - Kemik
Osteoklast öncülündeki RANKL'e bağlanan ve osteoklastlara dönüşümü sağlayan reseptör {{c1::RANK}}'dır;Histoloji - Dokular - Kemik
RANKL'i bağlayarak RANK'a bağlanmasını engelleyen, osteoblastlardan salınan protein {{c1::osteoprotegerin (OPG)}}'dir;Histoloji - Dokular - Kemik
Howship lakünası {{c1::osteoklast aktivitesinin}} açtığı kemik yıkım boşluğudur;Histoloji - Dokular - Kemik
İntramembranöz kemikleşmede mezenkimal hücreler {{c1::osteoblastlara}} farklanır; endokondral kemikleşmede ise {{c1::kıkırdak model}} üzerinde gerçekleşir;Histoloji - Dokular - Kemikleşme
Epifiz kıkırdağından diyafize doğru hipertrofik kondrositlerden salınan ve damar invazyonunu uyaran büyüme faktörü {{c1::VEGF}}'dir;Histoloji - Dokular - Kemikleşme
Doğumdan sonra epifizde oluşan kemikleşme merkezlerine {{c1::sekonder kemikleşme merkezleri}} adı verilir;Histoloji - Dokular - Kemikleşme
Primordiyal hematopoez {{c1::IU 3. haftada yolk kesesi mezoderminde}} izlenen megaloblastik eritropoezdir;Histoloji - Dokular - Hematopoez
Tüm kan hücrelerinin öncüsü olan pluripotent kök hücreye {{c1::hemasitoblast (hematopoetik kök hücre)}} adı verilir;Histoloji - Dokular - Hematopoez
Eritropoezi uyaran, böbrek jukstatübüler intertisyel hücrelerinden salınan hormon {{c1::eritropoetin}}'dir;Histoloji - Dokular - Hematopoez
Eritropoetin salınımını tetikleyen hipoksi faktörü {{c1::HIF 1-alfa}}'dır;Histoloji - Dokular - Hematopoez
Eritropoezi uyaran transkripsiyon faktörü {{c1::GATA-1}}'dir;Histoloji - Dokular - Hematopoez
T lenfosit oluşmasında görev alan transkripsiyon faktörü {{c1::GATA-3}}, B lenfosit oluşmasında {{c1::Pax5}}'dir;Histoloji - Dokular - Hematopoez
Granülopoezde ilk nonspesifik (azurofilik, primer) granül sentezi {{c1::promyelosit}} aşamasında başlar;Histoloji - Dokular - Hematopoez
Granülopoezde spesifik (sekonder) granül sentezi {{c1::myelosit}} aşamasında yapılır;Histoloji - Dokular - Hematopoez
Trombopoezde megakaryositlerin endomitoz göstermesi {{c1::trombopoetin (karaciğer ve böbrekten salınan)}} etkisiyledir;Histoloji - Dokular - Hematopoez
İnsan kanının ortalama hacmi {{c1::5,5 litre}}'dir; bunun {{c1::3 litresi}} plazmadır;Histoloji - Dokular - Kan
Plazmadan pıhtılaşma faktörlerinin uzaklaştırılmasıyla {{c1::serum}} elde edilir;Histoloji - Dokular - Kan
Plazmada en çok bulunan, en küçük ve kanı damarda tutan protein {{c1::albumin}}'dir;Histoloji - Dokular - Kan
Eritrositin temel integral transmembran proteini {{c1::glikoforin}}'dir; ABO kan grubunun karbonhidrat molekülleri buna tutunur;Histoloji - Dokular - Eritrosit
HCO3-Cl değişim kanalı olarak çalışan eritrosit integral membran proteini {{c1::Band 3}}'tür;Histoloji - Dokular - Eritrosit
Erişkin hemoglobini HbA {{c1::2alfa-2beta}} globin zinciri içerir;Histoloji - Dokular - Eritrosit
Fötal hemoglobin HbF {{c1::2alfa-2gama}} zinciri taşır ve oksijene afinitesi {{c1::erişkin Hb'den daha güçlüdür}};Histoloji - Dokular - Eritrosit
Kanda en fazla sayıda bulunan lökosit türü {{c1::nötrofil}}'dir;Histoloji - Dokular - Lökosit
Nötrofil sekonder granüllerinde {{c1::alkalen fosfataz}} izlenirken primer granüllerde bulunmaz; bu bir belirteç özelliğidir;Histoloji - Dokular - Nötrofil
Nötrofil primer granüllerinde {{c1::elastaz ve myeloperoksidaz}}, sekonder granüllerinde {{c1::lizozim ve laktoferrin}} izlenir;Histoloji - Dokular - Nötrofil
Eozinofil spesifik (sekonder) granülündeki kristalloid yapıda en önemli protein {{c1::major basic protein}}'dir;Histoloji - Dokular - Eozinofil
Bazofil granülleri {{c1::metakromazi}} gösterir;Histoloji - Dokular - Bazofil
Dokuda plazma hücresine dönüşerek antikor salgılayan lenfosit {{c1::B lenfosit}}'tir;Histoloji - Dokular - Lenfosit
Dokudan tekrar dolaşıma dönebilen tek lökosit türü {{c1::lenfosit}}'tir;Histoloji - Dokular - Lenfosit
En büyük kan hücresi {{c1::monosit (18 µm)}}'tir;Histoloji - Dokular - Monosit
Trombosit merkezindeki granülomer kısmındaki alfa granüllerinin içeriği {{c1::fibrinojen ve koagülasyon faktörleri}}'dir; delta granülleri {{c1::ADP, ATP, serotonin ve histamin}} içerir;Histoloji - Dokular - Trombosit
Trombositin kalsiyum deposu olan membranöz kanal sistemi {{c1::yoğun tübüler sistem}}'dir;Histoloji - Dokular - Trombosit
"""

base_dir = r"C:\Users\FURKAN\Desktop\DUS\Histoloji"

for line in raw_text.split('\n'):
    if not line.strip(): continue
    parts = line.split(";")
    if len(parts) >= 2:
        title = parts[-1].lower() if len(parts) >= 2 else ""
        q = parts[0].lower()
        
        cat = None
        if "hücre" in title and "dokular" not in title and "doku" not in title: 
            cat = "Ünite 1 - Hücre"
        elif "epitel" in title or "epitel" in q: cat = "Ünite 2.a - Epitel Dokusu"
        elif "bağ" in title or "fibroblast" in title or "mast" in title or "kollajen" in title or "elastik" in title: cat = "Ünite 2.b - Bağ Dokusu"
        elif "yağ" in title or "adiposit" in q: cat = "Ünite 2.c - Yağ Dokusu"
        elif "kıkırdak" in title or "kondro" in q: cat = "Ünite 2.d - Kıkırdak Dokusu"
        elif "kemik" in title or "osteo" in q: cat = "Ünite 2.e - Kemik Dokusu"
        elif "kan" in title or "hematopoez" in title or "eritrosit" in q or "lökosit" in q: cat = "Ünite 2.f - Kan Dokusu"
        elif "doku" in title: cat = "Ünite 2.a - Epitel Dokusu" # fallback for generic dokular
        else: cat = "Ünite 1 - Hücre" # Default fallback
        
        folder = os.path.join(base_dir, cat)
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "cloze.txt"), "a", encoding="utf-8") as f:
            f.write(line + "\n")

print("Processed Part 1.")
