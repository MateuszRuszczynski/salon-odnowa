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

export const faq = faqEntries;
