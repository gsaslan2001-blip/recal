import os

cloze_text = """Solunum sisteminin gelişimini tamamladığı yaş {{c1::8}}'dir;Histoloji - Solunum Sistemi - Embriyoloji
Solunum sisteminin gelişimini başlatan uyarı molekülü {{c1::retinoik asit}}'tir;Histoloji - Solunum Sistemi - Embriyoloji
İlkel yutak ön alt bölümünde önce oluşan yapı {{c1::laringotrakeal oluk ve kese}}'dir;Histoloji - Solunum Sistemi - Embriyoloji
Akciğer tomurcuğundan bronş tomurcuğunun oluştuğu hafta {{c1::5. hafta}}'dır;Histoloji - Solunum Sistemi - Embriyoloji
Solunum ve sindirim kanallarını birbirinden ayıran yapı {{c1::trakeoözofageal septum}}'dur;Histoloji - Solunum Sistemi - Embriyoloji
Solunum yolları epitelinin embriyolojik kökeni {{c1::endoderm}}'dir;Histoloji - Solunum Sistemi - Embriyoloji
Epiteli çevreleyen bağ dokusu – düz kas – kıkırdak yapılarının embriyolojik kökeni {{c1::splanknik mezoderm}}'dir;Histoloji - Solunum Sistemi - Embriyoloji
Parietal plevranın embriyolojik kökeni {{c1::somatik mezoderm}}'dir;Histoloji - Solunum Sistemi - Embriyoloji
Larinks kıkırdaklarının embriyolojik kökeni {{c1::faringeal arklar}}'dır;Histoloji - Solunum Sistemi - Embriyoloji
Akciğer gelişiminde terminal bronşiollerin oluştuğu evre {{c1::pseudoglandüler evre}} (6-16. hf) olarak adlandırılır;Histoloji - Solunum Sistemi - Embriyoloji
Akciğer gelişiminde respiratuvar bronşiol ve alveol kanalının oluştuğu evre {{c1::kanaliküler evre}} (16-26. hf) olarak adlandırılır;Histoloji - Solunum Sistemi - Embriyoloji
Akciğer gelişiminde Tip 1 ve Tip 2 pnömositlerin meydana geldiği evre {{c1::terminal kese (ilkel alveol) evresi}} (26-40. hf) olarak adlandırılır;Histoloji - Solunum Sistemi - Embriyoloji
Pseudoglandüler evrenin hafta aralığı {{c1::6-16. hafta}}'dır;Histoloji - Solunum Sistemi - Embriyoloji
Kanaliküler evrenin hafta aralığı {{c1::16-26. hafta}}'dır;Histoloji - Solunum Sistemi - Embriyoloji
Terminal kese evresinin hafta aralığı {{c1::26-40. hafta}}'dır;Histoloji - Solunum Sistemi - Embriyoloji
Alveol evresinin aralığı {{c1::32. hafta – 8 yaş}}'tır;Histoloji - Solunum Sistemi - Embriyoloji
Genel solunum yolu epiteli {{c1::yalancı çok katlı silyalı prizmatik epitel}} (YÇE) olarak adlandırılır;Histoloji - Solunum Sistemi - Histoloji
Solunum yolu epitelinde en bol bulunan hücre tipi {{c1::silyalı hücreler}} olup tüm epitelın yaklaşık {{c2::%70}}'ini oluşturur;Histoloji - Solunum Sistemi - Hücre Tipleri
Solunum yolu epitelinde mukus (glikoprotein) salgılayan hücreler {{c1::goblet hücreleri}} olarak adlandırılır;Histoloji - Solunum Sistemi - Hücre Tipleri
Solunum yolunda goblet hücrelerinin tüm hücrelere oranı {{c1::%5-15}}'tir;Histoloji - Solunum Sistemi - Hücre Tipleri
Solunum yolunda kısa künt mikrovilluslar taşıyan ve duyusal sinir lifleriyle bağlantılı olan kemoreseptör hücreler {{c1::fırça hücreleri}} olarak adlandırılır;Histoloji - Solunum Sistemi - Hücre Tipleri
Katekolamin – serotonin – kalsitonin – bombesin içeren ve gümüşlemeyle boyanan nöroendokrin hücreler {{c1::küçük granüllü hücreler (Kulchitsky hücreleri)}} olarak adlandırılır;Histoloji - Solunum Sistemi - Hücre Tipleri
Küçük granüllü hücrelerin (Kulchitsky) ait olduğu sistem {{c1::diffüz nöroendokrin sistem (DNES)}}'tir;Histoloji - Solunum Sistemi - Hücre Tipleri
Küçük granüllü hücrelerin embriyolojik kökeni {{c1::nöral krest}}'tir;Histoloji - Solunum Sistemi - Hücre Tipleri
Solunum yolu epitelinde bazal membran üzerinde bulunan ve kök hücre işlevi gören hücreler {{c1::bazal hücreler}}'dir;Histoloji - Solunum Sistemi - Hücre Tipleri
Burnun vestibül kısmının epiteli {{c1::çok katlı yassı epitel}}'dir;Histoloji - Solunum Sistemi - Burun Histolojisi
Regio olfaktoryanın epiteli {{c1::mikrovillüslü YÇE}}'dir ve bu bölgede {{c2::goblet hücresi}} izlenmez;Histoloji - Solunum Sistemi - Burun Histolojisi
Regio respiratoryada havanın ısıtılmasını sağlayan yapı {{c1::yüzeyel venöz pleksuslar (kavernöz-erektil doku)}}'dır;Histoloji - Solunum Sistemi - Burun Histolojisi
Regio respiratoryada havanın nemlendirilmesini sağlayan hücreler ve yapılar {{c1::goblet hücreleri ve serömüköz bezler}}'dir;Histoloji - Solunum Sistemi - Burun Histolojisi
Burun kanamalarının nedeni olan vasküler yapı {{c1::kavernöz (erektil) doku – yüzeyel venöz pleksuslar}}'dır;Histoloji - Solunum Sistemi - Burun Histolojisi
Regio olfaktoryada mitotik olarak aktif kök hücreler {{c1::bazal hücreler}}'dir;Histoloji - Solunum Sistemi - Regio Olfaktorya
Regio olfaktoryada kutuplaşma gösteren bipolar nöron tipi {{c1::koku (olfaktor) hücresi}}'dir;Histoloji - Solunum Sistemi - Regio Olfaktorya
Koku hücresinin apikalinde bulunan ve hareketsiz modifiye silya taşıyan genişlemiş dentrit yapısı {{c1::koku vezikülü}} olarak adlandırılır;Histoloji - Solunum Sistemi - Regio Olfaktorya
Koku hücresi aksonlarının etmoid kemiğin kribriform tabakasını geçerken aldığı isim {{c1::fila olfaktorya}}'dır;Histoloji - Solunum Sistemi - Regio Olfaktorya
Koku hücresi aksonlarının olfaktor bulbusta sinaps kurduğu hücreler {{c1::mitral hücreler}}'dir;Histoloji - Solunum Sistemi - Regio Olfaktorya
Regio olfaktoryada fırça hücrelerinin sinaps kurduğu sinir {{c1::trigeminal sinir}}'dir;Histoloji - Solunum Sistemi - Regio Olfaktorya
Regio olfaktoryada en çok bulunan hücre tipi {{c1::destek (sustentacular) hücresi}}'dir;Histoloji - Solunum Sistemi - Regio Olfaktorya
Destek hücresinin salgıladığı protein {{c1::odorant binding protein (OBP)}}'dir;Histoloji - Solunum Sistemi - Regio Olfaktorya
Destek hücrelerinde bulunan ve yaşlanma pigmenti olarak bilinen madde {{c1::lipofuksin}}'dir;Histoloji - Solunum Sistemi - Regio Olfaktorya
Regio olfaktoryada dallı tubuloalveolar seröz bez yapısında olan bez {{c1::Bowman (olfaktor) bezi}} olarak adlandırılır;Histoloji - Solunum Sistemi - Regio Olfaktorya
Bowman bezinin salgısının koku algısındaki işlevi {{c1::koku moleküllerinin yakalanmasını sağlamak}}'tır;Histoloji - Solunum Sistemi - Regio Olfaktorya
OBP'nin koku hücrelerinde aktive ettiği G proteini {{c1::Golf}}'tür;Histoloji - Solunum Sistemi - Regio Olfaktorya
OBP aktivasyonunun koku hücresinde açtığı kanallar {{c1::Na ve Ca kanalları}}'dır;Histoloji - Solunum Sistemi - Regio Olfaktorya
OBP-Golf aktivasyonuyla koku hücrelerinde artan ikincil haberci {{c1::cAMP}}'dır;Histoloji - Solunum Sistemi - Regio Olfaktorya
Solunum yolu epiteli vokal kordlar hariç terminal bronşiole kadar {{c1::YÇE}}'dir;Histoloji - Solunum Sistemi - Genel Histoloji
Vokal kordların epiteli {{c1::çok katlı yassı epitel}}'dir;Histoloji - Solunum Sistemi - Larinks Histolojisi
Larinkste vokal kordların üstünde yer alan ve YÇE ile döşeli yapılar {{c1::sahte (false) vokal kordlar}}'dır;Histoloji - Solunum Sistemi - Larinks Histolojisi
Vokal kordların lamina propriasında zengin olan hücre tipi {{c1::mast hücreleri}}'dir;Histoloji - Solunum Sistemi - Larinks Histolojisi
Vokal kord çok katlı yassı epitelinin hemen altında bağ dokusu ara maddeden zengin – liflerden fakir bölge {{c1::Reinke boşluğu}} olarak adlandırılır;Histoloji - Solunum Sistemi - Larinks Histolojisi
Reinke boşluğunun vokal kord fonksiyonundaki rolü {{c1::vokal kordların titreşmesini sağlamak}}'tır;Histoloji - Solunum Sistemi - Larinks Histolojisi
Reinke boşluğunda enfeksiyon durumunda gelişen patolojik değişim {{c1::ödem}}'dir;Histoloji - Solunum Sistemi - Larinks Histolojisi
Vokal kordlarda elastik liflerin zengin olduğu ve vokal ligamenti yapan tabakalar {{c1::intermediate (ara) ve derin tabakalar}}'dır;Histoloji - Solunum Sistemi - Larinks Histolojisi
Trakea histolojisinde bazal membranın kalınlığı {{c1::30-40 µm}}'dir;Histoloji - Solunum Sistemi - Trakea Histolojisi
Trakea mukoza-submukoza arasındaki elastik liflere verilen isim {{c1::elastik membran}}'dır;Histoloji - Solunum Sistemi - Trakea Histolojisi
Trakeanın submukozasında bulunan bez tipi {{c1::serömüköz bezler}}'dir;Histoloji - Solunum Sistemi - Trakea Histolojisi
Trakenin kıkırdak şekli ve tipi {{c1::C şeklinde tam hyalin kıkırdak}}'tır;Histoloji - Solunum Sistemi - Trakea Histolojisi
Trakea kıkırdağının açık kalan arka kısmını dolduran doku {{c1::fibroelastik doku ve düz kas}}'tır;Histoloji - Solunum Sistemi - Trakea Histolojisi
Bronş histolojisinde trakea kıkırdağından farklı olarak kıkırdakların yapısı {{c1::parçalı}} olmasıdır;Histoloji - Solunum Sistemi - Bronş Histolojisi
Bronşlarda mukoza ile submukoza arasında bulunan tabaka {{c1::muskularis}}'tir;Histoloji - Solunum Sistemi - Bronş Histolojisi
Bronşiollerde kıkırdak ve submukozal bezlerin {{c1::izlenmez (bulunmaz)}}<br>---<br>Bronşiollerde kıkırdak ve submukozal bez kaybı ayırt edici özelliktir. Elastik lif ise zengindir.;Histoloji - Solunum Sistemi - Bronşiol Histolojisi
Bronşiollerde goblet hücrelerinin durumu {{c1::azalarak kaybolur}};Histoloji - Solunum Sistemi - Bronşiol Histolojisi
Terminal bronşiol ve distali {{c1::akciğer lobülü}} olarak adlandırılır;Histoloji - Solunum Sistemi - Akciğer Birimleri
Respiratuvar bronşiol ve distali {{c1::akciğer asinusu}} olarak adlandırılır;Histoloji - Solunum Sistemi - Akciğer Birimleri
Terminal bronşiolde tüm hücrelerin yaklaşık {{c1::%80}}'ini oluşturan hücre tipi {{c2::Club (Clara) hücreleri}}'dir;Histoloji - Solunum Sistemi - Terminal Bronşiol
Club hücrelerinin salgıladığı iki temel madde {{c1::sürfaktan benzeri materyal}} ve {{c2::CC16 proteini}}'dir;Histoloji - Solunum Sistemi - Terminal Bronşiol
Club hücresinin kubbe şekilli apikal tarafında bulunan yapılar {{c1::salgı granülleri}}'dir;Histoloji - Solunum Sistemi - Terminal Bronşiol
Gaz diffüzyonunun başladığı solunum yolu bölümü {{c1::respiratuvar bronşiol}}'dür;Histoloji - Solunum Sistemi - Respiratuvar Bronşiol
Alveollerin birbirine temas bölgelerinde hava geçişine izin veren yapılar {{c1::Kohn porları}} olarak adlandırılır;Histoloji - Solunum Sistemi - Alveol Histolojisi
Kohn porlarının klinik önemi {{c1::enfeksiyonun alveoller arasında kolayca yayılması}}'dır;Histoloji - Solunum Sistemi - Alveol Histolojisi
Alveol yüzeyinin yaklaşık {{c1::%95}}'ini örten pnömosit tipi {{c2::Tip I pnömosit}}'tir;Histoloji - Solunum Sistemi - Alveol Histolojisi
Sayı bakımından alveolde daha fazla olan pnömosit tipi {{c1::Tip II pnömosit}}'tir (Tip I'den 1.5 kat fazla);Histoloji - Solunum Sistemi - Alveol Histolojisi
Hava-kan bariyerinin yapısında yer alan pnömosit tipi {{c1::Tip I pnömosit}}'tir;Histoloji - Solunum Sistemi - Hava-Kan Bariyeri
Sürfaktan salgılayan pnömosit tipi {{c1::Tip II pnömosit (septal hücre)}}'tir;Histoloji - Solunum Sistemi - Alveol Histolojisi
Tip II pnömositlerin elektron mikroskobunda sürfaktan granüllerine verilen isim {{c1::lameller cisim}}'dir;Histoloji - Solunum Sistemi - Alveol Histolojisi
Alveole ulaşan ekzojenlerin fagositozunda görev alan ve toz hücreleri olarak da adlandırılan hücreler {{c1::alveoler makrofajlar (Dust hücreleri)}} olarak adlandırılır;Histoloji - Solunum Sistemi - Alveol Histolojisi
Hava-kan bariyerinin katmanları sırasıyla: {{c1::Tip I pnömosit – Tip I pnömosit bazal membranı – interstisyel doku – kapiller bazal membranı – kapiller endoteli}}'dir<br>---<br>Club hücresi – Tip II pnömosit – fırça hücresi – alveoler makrofaj bariyerin yapısında kabul edilmez.;Histoloji - Solunum Sistemi - Hava-Kan Bariyeri
Hava-kan bariyerinin kalınlaşmasının difüzyona etkisi {{c1::difüzyonu azaltır}};Histoloji - Solunum Sistemi - Hava-Kan Bariyeri
Sürfaktanın alveol fizyolojisindeki temel işlevi {{c1::yüzey gerilimini düşürerek alveolün kollabe olmasını engellemek}}'tir;Histoloji - Solunum Sistemi - Sürfaktan
Sürfaktanın akciğer mekaniğine katkısı {{c1::akciğer kompliansını artırmak ve atelektaziden korumak}}'tır;Histoloji - Solunum Sistemi - Sürfaktan
Sürfaktanın yüzey gerilimini düşüren temel molekülü {{c1::dipalmitoil fosfotidilkolin}}'dir;Histoloji - Solunum Sistemi - Sürfaktan
Dipalmitoil fosfotidilkolinin sürfaktan içindeki oranı {{c1::%40}}'tır;Histoloji - Solunum Sistemi - Sürfaktan
Akciğerin havasının dışarı çıkmasını engelleyen plevra tabakası {{c1::visseral plevra}}'dır;Histoloji - Solunum Sistemi - Plevra
Visseral plevranın epitel tipi {{c1::tek katlı yassı epitel (mezotelyum)}}'dir;Histoloji - Solunum Sistemi - Plevra
Göğüs boşluğuyla komşu olan plevra tabakası {{c1::parietal plevra}}'dır;Histoloji - Solunum Sistemi - Plevra
İki plevra tabakası arasında bulunan sıvı tipi {{c1::seröz plevral sıvı}}'dır;Histoloji - Solunum Sistemi - Plevra
Trakea epitelinde bazal membranın kalınlığının tanısal önemi: bu bulgu {{c1::trakea}} için tipiktir<br>---<br>30-40 µm kalınlık diğer solunum yolu segmentlerinden ayrıştırıcı özelliktir.;Histoloji - Solunum Sistemi - Trakea Histolojisi
BALT kısaltmasının açılımı {{c1::bronchus associated lymphatic tissue}}'dir;Histoloji - Solunum Sistemi - Trakea Histolojisi
Trakea lenfatik dokusunun (BALT) lamina propriadaki dağılımı {{c1::nodüler ve diffüz}}'dur;Histoloji - Solunum Sistemi - Trakea Histolojisi"""

recall_text = """Solunum sisteminin gelişimini tamamladığı yaş kaçtır?;8 yaş --- Embriyolojik gelişim IU 4. haftada ön barsak endoderminin retinoik asit uyarısıyla laringotrakeal oluk ve kese oluşturmasıyla başlar. Olgun alveol yapısı doğumdan önce izlenmez.;Histoloji - Solunum Sistemi - Embriyoloji
IU 4. haftada ön barsak endodermini solunum kanalı gelişimine yönlendiren molekül ne olarak adlandırılır?;Retinoik asit --- Komşu mezodermden gelir. Laringotrakeal oluk-kese → akciğer tomurcuğu → bronş tomurcuğu zincirini başlatır.;Histoloji - Solunum Sistemi - Embriyoloji
Solunum ve sindirim kanallarını birbirinden ayıran embriyolojik yapı ne olarak adlandırılır?;Trakeoözofageal septum --- Bu septum gelişmezse trakeoözofageal fistül oluşur. Klinik önem taşır.;Histoloji - Solunum Sistemi - Embriyoloji
Solunum yolları epitelinin embriyolojik kökeni nedir?;Endoderm --- Epiteli çevreleyen bağ dokusu – düz kas – kıkırdak splanknik mezoderm kökenlidir. Parietal plevra somatik mezoderm kökenlidir.;Histoloji - Solunum Sistemi - Embriyoloji
Terminal bronşiollerin oluştuğu akciğer gelişim evresi ne olarak adlandırılır?;Pseudoglandüler evre (6-16. hafta) --- Kanaliküler: 16-26. hf (respiratuvar bronşiol). Terminal kese: 26-40. hf (Tip I-II pnömosit). Alveol: 32. hf – 8 yaş.;Histoloji - Solunum Sistemi - Embriyoloji
Tip I ve Tip II pnömositlerin ilk meydana geldiği akciğer gelişim evresi ne olarak adlandırılır?;Terminal kese (ilkel alveol) evresi (26-40. hafta) --- Bu evrede doğum gerçekleşirse prematüre bebekte sürfaktan eksikliği (RDS) gelişebilir.;Histoloji - Solunum Sistemi - Embriyoloji
Solunum yolunda kısa künt mikrovilluslar taşıyan ve duyusal sinir lifleriyle bağlantılı olan kemoreseptör hücreler ne olarak adlandırılır?;Fırça hücreleri --- YÇE içindeki hücrelerden biridir. Regio olfaktoryada trigeminal sinirle bağlantı kurar ve mukozadaki hareket algısını iletir.;Histoloji - Solunum Sistemi - Hücre Tipleri
Katekolamin – serotonin – kalsitonin – bombesin salgılayan ve gümüşlemeyle boyanan solunum yolu hücreleri ne olarak adlandırılır?;Küçük granüllü hücreler (Kulchitsky hücreleri) --- Nöral krest kökeni. DNES (diffüz nöroendokrin sistem) üyesi. Bazal hücrelere benzer görünümde ancak sekretuar granül içerir.;Histoloji - Solunum Sistemi - Hücre Tipleri
Solunum yolu epitelinde en bol bulunan hücre tipi hangisidir ve yaklaşık oranı nedir?;Silyalı hücreler - yaklaşık %70 --- Prizmatik yapıda. Mukusa doğru uzanan silyaları var. Mukosilier klirensin temel aktörü.;Histoloji - Solunum Sistemi - Hücre Tipleri
Trakea histolojisinde bazal membranın kalınlığı nedir?;30-40 µm --- Bu kalınlık trakea için tipiktir. Diğer solunum yolu segmentlerinde bu kadar kalın değildir.;Histoloji - Solunum Sistemi - Trakea Histolojisi
Trakea mukoza-submukoza arasındaki elastik liflere verilen isim nedir?;Elastik membran --- Bronşlarda bu tabaka arasına muskularis (düz kas) eklenir. Trakea histolojisinde mukoza-submukoza arasındaki yapıyı elastik membran olarak tanımla.;Histoloji - Solunum Sistemi - Trakea Histolojisi
Trakea kıkırdağının şekli ve türü nedir?;C şeklinde tam hyalin kıkırdak --- Bronşlarda kıkırdak parçalı yapıdadır. Trakea kıkırdağının açık arka kısmı fibroelastik doku ve düz kas ile tamamlanır.;Histoloji - Solunum Sistemi - Trakea Histolojisi
Bronşiolleri bronşlardan histolojik olarak ayıran en belirgin iki özellik nedir?;Kıkırdak ve submukozal bezlerin yokluğu --- Bronşiollerde goblet hücreleri de azalarak kaybolur. Elastik lif ise zengindir. Epitel YÇE'den tek katlı prizmatik -> tek katlı kübik epitele dönüşür.;Histoloji - Solunum Sistemi - Bronşiol Histolojisi
Terminal bronşiol ve distaline verilen isim nedir?;Akciğer lobülü --- Respiratuvar bronşiol ve distali akciğer asinusu olarak adlandırılır. Pawlina-Ross histoloji kitabında bronşiol ve distali lobül – terminal bronşiol ve distali asinus şeklinde tanımlanır.;Histoloji - Solunum Sistemi - Akciğer Birimleri
Respiratuvar bronşiol ve distaline verilen isim nedir?;Akciğer asinusu --- Terminal bronşiol ve distali akciğer lobülüdür. İki kavramın sınırı kaynağa göre farklılık gösterir.;Histoloji - Solunum Sistemi - Akciğer Birimleri
Terminal bronşiolde yaklaşık %80'ini oluşturan hücre tipi ne olarak adlandırılır?;Club (Clara) hücreleri --- Kubbe şekilli – apikal salgı granüllü. Sürfaktan benzeri materyal ve CC16 proteini salgılar. Kök hücre işlevi var. Detoksifikasyon ve antimikrobiyal peptid salınımı yapar.;Histoloji - Solunum Sistemi - Terminal Bronşiol
Club hücresinin terminal bronşiol epitelindeki iki temel işlevini belirtin?;Sürfaktan benzeri materyal salgılamak ve kök hücre görevi üstlenmek --- Ayrıca CC16 proteini salgılar – detoksifikasyon ve antimikrobiyal peptid-sitokin salınımı yapar.;Histoloji - Solunum Sistemi - Terminal Bronşiol
Gaz diffüzyonunun başladığı solunum yolu bölümü ne olarak adlandırılır?;Respiratuvar bronşiol --- Terminal bronşiol de gaz değişimi olmaz. Respiratuvar bronşiol ve distaline akciğer asinusu denir.;Histoloji - Solunum Sistemi - Respiratuvar Bronşiol
Alveollerin birbirine temas bölgelerinde hava geçişine izin veren yapılar ne olarak adlandırılır?;Kohn porları --- Enfeksiyonun alveoller arasında kolayca yayılmasına zemin hazırlar.;Histoloji - Solunum Sistemi - Alveol Histolojisi
Alveoller arası septumda ekzojenlerin fagositozundan sorumlu hücreler ne olarak adlandırılır?;Alveoler makrofajlar (Dust-Toz hücreleri) --- Hava-kan bariyerinin yapısına dahil edilmez. Alveolün iç yüzünde de bulunur.;Histoloji - Solunum Sistemi - Alveol Histolojisi
Alveolün yaklaşık %95'ini örten pnömosit tipi ile sayıca daha fazla olan pnömosit tipi arasındaki fark nedir?;Tip I yüzeyin %95'ini örter – Tip II sayıca 1.5 kat fazladır --- Tip I hava-kan bariyerinde yer alır. Tip II sürfaktan salgılar ve kök hücre olarak Tip I'e dönüşebilir.;Histoloji - Solunum Sistemi - Alveol Histolojisi
Hava-kan bariyerinin yapısında yer almayan hücre ve yapılar hangileridir?;Club hücresi – Tip II pnömosit – fırça hücresi – alveoler makrofaj --- Bariyer: Tip I pnömosit – Tip I bazal membranı – interstisyel doku – kapiller bazal membranı – kapiller endoteli (5 katman).;Histoloji - Solunum Sistemi - Hava-Kan Bariyeri
Hava-kan bariyerinin kalınlaşmasının (örneğin fibrozis) difüzyona etkisi nedir?;Difüzyonu azaltır --- Bariyer aynı zamanda gaz difüzyon membranıdır. Kalınlaşma → O2-CO2 difüzyonu bozulur → hipoksi.;Histoloji - Solunum Sistemi - Hava-Kan Bariyeri
Tip II pnömositlerin elektron mikroskobunda sürfaktan granüllerine verilen isim nedir?;Lameller cisim --- Tip II pnömosit – septal hücre olarak da bilinir. Kök hücre özelliği taşır – Tip I'e dönüşür.;Histoloji - Solunum Sistemi - Alveol Histolojisi
Sürfaktanın yüzey gerilimini düşüren temel molekülü ne olarak adlandırılır?;Dipalmitoil fosfotidilkolin --- Sürfaktanın %40'ını oluşturur. Kolesterol ve sürfaktan proteinleri de sürfaktan içeriğinde yer alır.;Histoloji - Solunum Sistemi - Sürfaktan
Sürfaktan eksikliğinde gelişen akciğer patolojisi ne olarak adlandırılır?;Atelektazi (akciğerin kollabe olması) --- Prematüre bebeklerde RDS (respiratuvar distres sendromu) temel mekanizması sürfaktan yetersizliğidir. Sürfaktan ayrıca akciğer kompliansını artırır.;Histoloji - Solunum Sistemi - Sürfaktan
Regio olfaktoryada koku moleküllerine bağlanan ve koku hücrelerinin depolarizasyonunu başlatan protein ne olarak adlandırılır?;Odorant binding protein (OBP) --- OBP -> Golf aktivasyonu -> cAMP artışı -> Na ve Ca kanalları açılır -> depolarizasyon. OBP'yi destek hücreleri ve Bowman bezi salgılar.;Histoloji - Solunum Sistemi - Regio Olfaktorya
Regio olfaktoryada koku moleküllerinin yakalanmasını sağlayan seröz bezin adı nedir?;Bowman (olfaktor) bezi --- Dallı tubuloalveolar seröz yapıda. Destek hücreleriyle birlikte OBP salgılar ve lipofuksin içerir.;Histoloji - Solunum Sistemi - Regio Olfaktorya
Koku hücresinin myelinsiz aksonlarının etmoid kemiğin kribriform tabakasını geçerken aldığı kolektif isim nedir?;Fila olfaktorya --- Aksonlar olfaktor bulbustaki glomerül yapılarında mitral hücrelerle sinaps yapar.;Histoloji - Solunum Sistemi - Regio Olfaktorya
Vokal kord çok katlı yassı epitelinin hemen altında bağ dokusu ara maddeden zengin – liflerden fakir bölge ne olarak adlandırılır?;Reinke boşluğu --- Vokal kord titreşimini sağlar. Enfeksiyonda ödeme uğrar. Altındaki ara ve derin tabakalar elastik liften zengindir – vokal ligamenti oluşturur.;Histoloji - Solunum Sistemi - Larinks Histolojisi
Larinks vokal kordlarını kapsayan tabakada öne çıkan hücre tipi nedir?;Mast hücreleri --- Vokal kord lamina propriası mast hücrelerinden zengindir. Larinksin diğer tüm lamina propria alanlarında serömüköz bezler izlenir.;Histoloji - Solunum Sistemi - Larinks Histolojisi
Visseral plevranın epitel tipi nedir ve temel işlevi nedir?;Tek katlı yassı epitel (mezotelyum) – akciğerdeki havanın dışarı çıkmasını engeller --- Apikal mikrovillusları var. Altında elastik liflerin yaptığı bazal lamina bulunur. Parietal tabaka daha kalın – göğüs boşluğuyla komşu.;Histoloji - Solunum Sistemi - Plevra
İki plevra tabakası arasındaki boşlukta bulunan sıvı ne olarak adlandırılır?;Seröz plevral sıvı --- Visseral (iç-ince) ve parietal (dış-kalın) tabaka arasında yer alır. Akciğer hareketini kayganlaştırır.;Histoloji - Solunum Sistemi - Plevra
Bronşiollerde epitelin YÇE'den geçiş sırası nedir?;YÇE -> tek katlı prizmatik -> tek katlı kübik --- Respiratuvar bronşiollerde kübik epitel ve Clara hücreleri. Distale gittikçe Clara hücresi oranı artar.;Histoloji - Solunum Sistemi - Bronşiol Histolojisi
Larinks kıkırdaklarının embriyolojik kökeni nedir?;Faringeal arklar --- Larinks kıkırdakları faringeal ark kökenli – diğer solunum yolu kıkırdak ve bağ dokusu splanknik mezoderm kökenlidir.;Histoloji - Solunum Sistemi - Embriyoloji
BALT kısaltması neyi ifade eder ve hangi yapıda izlenir?;Bronchus Associated Lymphatic Tissue – trakea lamina propriasında nodüler ve diffüz lenfatik doku olarak izlenir --- Mukoza ile submukoza arasında bulunur. Solunum sisteminin lokal immün savunmasını sağlar.;Histoloji - Solunum Sistemi - Trakea Histolojisi"""

# Find destination folder
base_dir = r"C:\Users\FURKAN\Desktop\DUS\Histoloji"
target_dir = ""
for d in os.listdir(base_dir):
    if "Solunum" in d:
        target_dir = os.path.join(base_dir, d)
        break

if target_dir:
    # Save Cloze
    with open(os.path.join(target_dir, "cloze.txt"), "a", encoding="utf-8") as f:
        f.write("\n" + cloze_text + "\n")
    
    # Save Recall
    with open(os.path.join(target_dir, "Aktif_Recall_Sorulari.txt"), "a", encoding="utf-8") as f:
        f.write("\n" + recall_text + "\n")
    
    print(f"Successfully added Solunum questions to {target_dir}")
else:
    print("Solunum folder not found.")
