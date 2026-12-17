export const site = {
  phone: '789 324 044',
  tel: 'tel:+48789324044',
  email: 'p.bryndzia@gmail.com',
  address: 'ul. Dworcowa 17b, Pieniężno',
  map: 'https://www.google.com/maps/search/?api=1&query=ul.+Dworcowa+17b%2C+Pieni%C4%99%C5%BCno',
  facebook: 'https://www.facebook.com/profile.php?id=100093528960592',
  instagram: 'https://www.instagram.com/odnowa_salonurody_/',
};

export const nav = [
  { href: '#opisy', label: 'Zabiegi' },
  { href: '#zabiegi', label: 'Cennik' },
  { href: '#efekty', label: 'Efekty' },
  { href: '#o-mnie', label: 'O mnie' },
  { href: '#kontakt', label: 'Kontakt' },
];

type Item = { name: string; price: string; note?: string };

export const categories: { id: string; label: string; items: Item[] }[] = [
  {
    id: 'rzesy-brwi',
    label: 'Rzęsy i brwi',
    items: [
      { name: 'Stylizacja rzęs', price: '160 zł', note: '1:1, objętość, mega volume, wispy, mokry efekt, 8D' },
      { name: 'Lifting rzęs', price: '120 zł', note: 'Unosi i podkręca naturalne rzęsy' },
      { name: 'Henna rzęs', price: '30 zł' },
      { name: 'Laminacja brwi z botoksem i farbką', price: '120 zł' },
      { name: 'Henna brwi z regulacją', price: '40 zł' },
      { name: 'Henna pudrowa', price: '60 zł' },
      { name: 'Depilacja wąsika, brwi lub uszu', price: '30 zł', note: 'Cena za każdy obszar' },
    ],
  },
  {
    id: 'twarz',
    label: 'Twarz',
    items: [
      { name: 'Oczyszczanie wodorowe', price: '150–200 zł', note: 'Oczyszcza, odświeża i nawilża' },
      { name: 'Peeling kawitacyjny', price: '100–150 zł' },
      { name: 'Peeling chemiczny Peel Mission', price: '200–250 zł', note: 'Niedoskonałości, przebarwienia, struktura skóry' },
      { name: 'Mikrodermabrazja', price: '200 zł' },
      { name: 'Fala radiowa bezigłowa', price: '150 zł' },
      { name: 'Mezoterapia mikroigłowa', price: '300 zł', note: 'Jędrność i elastyczność skóry' },
      { name: 'Mezoterapia bezigłowa', price: '250 zł' },
      { name: 'Mezoterapia igłowa', price: 'wycena indywidualna', note: 'Po kwalifikacji' },
      { name: 'Zabieg bankietowy', price: '200 zł', note: 'Przed ważnym wydarzeniem' },
      { name: 'Terapia światłem LED', price: 'wycena indywidualna' },
    ],
  },
  {
    id: 'dlonie-cialo',
    label: 'Dłonie i ciało',
    items: [
      { name: 'Manicure żelowy', price: '90 zł' },
      { name: 'Hybryda', price: '80 zł' },
      { name: 'Pedicure z opracowaniem stóp', price: '80 zł' },
      { name: 'Parafina na dłonie', price: '50 zł' },
      { name: 'Mezoterapia mikroigłowa dłoni', price: '150 zł' },
      { name: 'Mezoterapia mikroigłowa skóry głowy', price: '200 zł' },
      { name: 'Presoterapia – drenaż limfatyczny', price: '50–100 zł', note: 'Na uczucie ciężkości nóg' },
    ],
  },
];

// Opisy zabiegów: z dużym zdjęciem i bez
export const featured = [
  { name: 'Stylizacja rzęs', text: 'Podkreśl swoje spojrzenie i ciesz się pięknymi rzęsami każdego dnia. Od subtelnych stylizacji 1:1 po efektowne objętości, mega volume, wispy i mokry efekt. Każda stylizacja dobierana jest indywidualnie do urody oraz kształtu oka.', price: 'od 160 zł', image: 'instagram-06-rzesy-8d.jpg', alt: 'Stylizacja rzęs' },
  { name: 'Lifting i laminacja rzęs', text: 'Idealne rozwiązanie dla miłośniczek naturalnego piękna. Zabieg podkreśla, unosi i podkręca naturalne rzęsy, nadając spojrzeniu świeżości.', price: 'od 120 zł', image: 'instagram-07-lifting-rzes-laminacja-brwi-przed-po.jpg', alt: 'Lifting rzęs i laminacja brwi, przed i po' },
  { name: 'Stylizacja i laminacja brwi', text: 'Odpowiednio dobrany kształt, kolor i ułożenie włosków pozwalają podkreślić rysy twarzy oraz nadać brwiom estetyczny wygląd.', price: 'od 120 zł', image: 'instagram-04-laminacja-brwi-i-rzesy.jpg', alt: 'Laminacja brwi i stylizacja rzęs' },
  { name: 'Oczyszczanie wodorowe', text: 'Wieloetapowy zabieg wspierający oczyszczenie, odświeżenie i nawilżenie skóry. Doskonały wybór dla osób, które pragną zadbać o kondycję swojej cery i przywrócić jej naturalny blask.', price: '150–200 zł', image: 'facebook-03-zabieg-na-twarz-przed-po.jpg', alt: 'Zabieg na twarz, przed i po' },
  { name: 'Peelingi chemiczne Peel Mission', text: 'Indywidualnie dobrane terapie kwasowe wspierające pielęgnację skóry z niedoskonałościami, przebarwieniami, oznakami starzenia oraz nierówną strukturą.', price: '200–250 zł', image: 'instagram-05-terapia-peptydowa-przed-po.jpg', alt: 'Terapia peptydowa, przed i po' },
];

export const treatments = [
  { name: 'Mezoterapia mikroigłowa', text: 'Zabieg stymulujący naturalne procesy regeneracyjne skóry, wspierający poprawę jej jędrności, elastyczności i struktury.', price: 'od 300 zł' },
  { name: 'Mezoterapia igłowa', text: 'Zabieg ukierunkowany na poprawę nawilżenia i kondycji skóry. Preparaty dobierane są indywidualnie do potrzeb oraz obszaru zabiegowego, po odpowiedniej kwalifikacji.', price: 'wycena indywidualna' },
  { name: 'Zabieg bankietowy', text: 'Idealne przygotowanie skóry przed ważnym wydarzeniem. Pielęgnacja ukierunkowana na nawilżenie, rozświetlenie i świeży wygląd cery.', price: 'od 200 zł' },
  { name: 'Presoterapia – drenaż limfatyczny', text: 'Zabieg wykorzystujący kontrolowany ucisk pneumatyczny, wspierający przepływ limfy oraz pomagający zmniejszyć uczucie ciężkości nóg.', price: '50–100 zł' },
  { name: 'Terapia światłem LED', text: 'Uzupełnienie profesjonalnych zabiegów pielęgnacyjnych, wspierające kondycję i regenerację skóry.', price: 'wycena indywidualna' },
];

export const faq = [
  { q: 'Jak umówić wizytę?', a: 'Zadzwoń pod 789 324 044 albo napisz do mnie na Facebooku lub Instagramie.' },
  { q: 'Jak długo trzymają się przedłużane rzęsy?', a: 'Przy odpowiedniej pielęgnacji 3–4 tygodnie. Po tym czasie zalecane jest uzupełnienie.' },
  { q: 'Jak pielęgnować rzęsy po zabiegu?', a: 'Przez pierwsze 24–48 godzin unikaj wody i pary. Nie pocieraj oczu, śpij na plecach lub boku. Do demakijażu używaj płynu micelarnego bez oleju i regularnie czesz rzęsy szczoteczką.' },
  { q: 'Czy zabiegi są bezpieczne dla wrażliwej skóry?', a: 'Tak. Każdy zabieg poprzedza konsultacja, podczas której dobieram metodę i preparaty do Twojej skóry. W razie wątpliwości wykonuję test alergiczny.' },
  { q: 'Czy są vouchery podarunkowe?', a: 'Tak, na dowolną kwotę lub wybrany zabieg. Do odbioru w salonie.' },
];
