# RECALL Veri Yönetim Rehberi

Uygulamadaki tüm notlar ve flaş kartlar `data/` klasörü altındaki dosyalarda tutulur. Verileri daha kolay yönetebilmeniz için sistemi parçalara ayırdım.

## Dosya Yapısı

- `data/index.ts`: Tüm derslerin birleştirildiği ana dosya.
- `data/endodonti.ts`: Endodonti dersine ait tüm ünite ve notlar.
- `data/fizyoloji.ts`: Fizyoloji dersine ait tüm ünite ve notlar.
- ... (Diğer dersler için benzer dosyalar)

## Yeni Bir Ders Ekleme

1.  `data/` klasörü içinde yeni bir dosya oluşturun (Örn: `cerrahi.ts`).
2.  Dosya içine şu formatta verinizi ekleyin:

```typescript
export const Cerrahi = {
  "Ünite Adı 1": [
    {
      type: "recall", // recall (normal) veya cloze
      question: "Soru metni buraya",
      answer: "Cevap metni buraya",
      context: "Detaylı açıklama (isteğe bağlı)",
      title: "Başlık"
    },
    // Diğer kartlar...
  ],
  "Ünite Adı 2": [
    // ...
  ]
};
```

3.  `data/index.ts` dosyasını açın ve yeni dersinizi içeri aktarıp `flashcardData` nesnesine ekleyin:

```typescript
import { Cerrahi } from './cerrahi'; // 1. Import edin

export const flashcardData: any = {
  // ... diğerleri
  "Ağız Cerrahisi": Cerrahi // 2. Buraya ekleyin
};
```

## Mevcut Bir Dersi Düzenleme

İlgili dersin dosyasını (Örn: `endodonti.ts`) açıp istediğiniz değişikliği yapabilirsiniz. Kaydettiğinizde ve uygulama yeniden yüklendiğinde değişiklikler yansıyacaktır.

## Notlar

- Dosya isimlerinde Türkçe karakter veya boşluk kullanmamaya özen gösterin (Endodonti -> `endodonti.ts` gibi).
- `type` alanı `recall` (soru-cevap) veya `cloze` (boşluk doldurma) olabilir.
- Eğer Cloze kullanacaksanız soru metni içinde `{{c1::saklı kelime}}` formatını kullanın.
