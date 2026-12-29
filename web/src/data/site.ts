import faqEntries from '../../../backend/data/faq.json';
import pricing from '../../../backend/data/pricing.json';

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

export const categories: { id: string; label: string; items: Item[] }[] = pricing;

export const featured = [
  { name: 'Stylizacja rzęs', text: 'Od subtelnych stylizacji 1:1 po mega volume, wispy i mokry efekt. Dobierane indywidualnie do urody i kształtu oka.', price: '190 zł', image: 'instagram-06-rzesy-8d.jpg', alt: 'Stylizacja rzęs' },
  { name: 'Lifting rzęs', text: 'Unosi i podkręca naturalne rzęsy, dzięki czemu spojrzenie nabiera świeżości bez przedłużania.', price: '120 zł', image: 'lifting-rzes-przed-po.jpg', alt: 'Lifting rzęs, przed i po' },
  { name: 'Zabieg liftingujący', text: 'Zabieg ukierunkowany na poprawę napięcia i jędrności skóry.', price: '350 zł', image: 'facebook-03-zabieg-na-twarz-przed-po.jpg', alt: 'Zabieg liftingujący, przed i po' },
  { name: 'Laminacja brwi i lifting rzęs', text: 'Dwa zabiegi na jednej wizycie: ułożone, podkreślone brwi oraz uniesione i podkręcone rzęsy.', price: 'brwi 120 zł · rzęsy 120 zł', image: 'laminacja-brwi-i-lifting-rzes.jpg', alt: 'Efekt laminacji brwi i liftingu rzęs' },
  { name: 'Oczyszczanie wodorowe', text: 'Wieloetapowy zabieg, który oczyszcza, odświeża i nawilża skórę, przywracając jej naturalny blask.', price: 'od 200 zł', image: 'oczyszczanie-wodorowe-przed-po.jpg', alt: 'Oczyszczanie wodorowe, przed i po' },
  { name: 'Peeling chemiczny – przebarwienia', text: 'Indywidualnie dobrana terapia kwasowa wspierająca pielęgnację skóry z przebarwieniami i nierównym kolorytem.', price: '200 zł', image: 'peeling-chemiczny-bez-rozmycia.jpg', alt: 'Peeling chemiczny na przebarwienia, przed i po', square: true },
];

export const treatments = [
  { name: 'Mezoterapia mikroigłowa', text: 'Zabieg stymulujący naturalne procesy regeneracyjne skóry, wspierający poprawę jej jędrności, elastyczności i struktury.', price: '320 zł' },
  { name: 'Mezoterapia igłowa', text: 'Zabieg ukierunkowany na poprawę nawilżenia i kondycji skóry. Preparaty dobierane są indywidualnie do potrzeb oraz obszaru zabiegowego, po odpowiedniej kwalifikacji.', price: '350 zł' },
  { name: 'Zabieg bankietowy', text: 'Idealne przygotowanie skóry przed ważnym wydarzeniem. Pielęgnacja ukierunkowana na nawilżenie, rozświetlenie i świeży wygląd cery.', price: '250 zł' },
  { name: 'Presoterapia – drenaż limfatyczny', text: 'Zabieg wykorzystujący kontrolowany ucisk pneumatyczny, wspierający przepływ limfy oraz pomagający zmniejszyć uczucie ciężkości nóg.', price: '80 zł' },
];

export const faq = faqEntries;
