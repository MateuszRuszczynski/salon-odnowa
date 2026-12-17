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

export const faq = [
  { q: 'Jak umówić wizytę?', a: 'Wizyty umawiamy wyłącznie telefonicznie pod numerem 789 324 044. Możesz też napisać na Facebooku lub Instagramie.' },
  { q: 'Jak długo trzymają się przedłużane rzęsy?', a: 'Przy odpowiedniej pielęgnacji 3–4 tygodnie. Po tym czasie zalecane jest uzupełnienie.' },
  { q: 'Jak pielęgnować rzęsy po zabiegu?', a: 'Przez pierwsze 24–48 godzin unikaj wody i pary. Nie pocieraj oczu, śpij na plecach lub boku. Do demakijażu używaj płynu micelarnego bez oleju i regularnie czesz rzęsy szczoteczką.' },
  { q: 'Czy zabiegi są bezpieczne dla wrażliwej skóry?', a: 'Tak. Każdy zabieg poprzedza konsultacja, podczas której dobieram metodę i preparaty do Twojej skóry. W razie wątpliwości wykonuję test alergiczny.' },
  { q: 'Czy są vouchery podarunkowe?', a: 'Tak, na dowolną kwotę lub wybrany zabieg. Do odbioru w salonie.' },
];
