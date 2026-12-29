import contact from '../../../backend/data/contact.json';
import faqEntries from '../../../backend/data/faq.json';
import pricing from '../../../backend/data/pricing.json';

const telephone = `+48${contact.phone.replaceAll(' ', '')}`;

export const site = {
  phone: contact.phone,
  telephone,
  tel: `tel:${telephone}`,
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

const prices = new Map(categories.flatMap((c) => c.items.map((i) => [i.name, i.price] as const)));

export function priceOf(name: string) {
  const price = prices.get(name);
  if (!price) throw new Error(`No price for "${name}" in pricing.json`);
  return price;
}

export const featured = [
  { name: 'Stylizacja rzęs', text: 'Od subtelnych stylizacji 1:1 po mega volume, wispy i mokry efekt. Dobierane indywidualnie do urody i kształtu oka.', price: priceOf('Stylizacja rzęs'), image: 'instagram-06-rzesy-8d.jpg', alt: 'Stylizacja rzęs' },
  { name: 'Lifting rzęs', text: 'Unosi i podkręca naturalne rzęsy, dzięki czemu spojrzenie nabiera świeżości bez przedłużania.', price: priceOf('Lifting rzęs'), image: 'lifting-rzes-przed-po.jpg', alt: 'Lifting rzęs, przed i po' },
  { name: 'Zabieg liftingujący', text: 'Zabieg ukierunkowany na poprawę napięcia i jędrności skóry.', price: priceOf('Zabieg liftingujący'), image: 'facebook-03-zabieg-na-twarz-przed-po.jpg', alt: 'Zabieg liftingujący, przed i po' },
  { name: 'Laminacja brwi i lifting rzęs', text: 'Dwa zabiegi na jednej wizycie: ułożone, podkreślone brwi oraz uniesione i podkręcone rzęsy.', price: `brwi ${priceOf('Laminacja brwi z botoksem i farbką')} · rzęsy ${priceOf('Lifting rzęs')}`, image: 'laminacja-brwi-i-lifting-rzes.jpg', alt: 'Efekt laminacji brwi i liftingu rzęs' },
  { name: 'Oczyszczanie wodorowe', text: 'Wieloetapowy zabieg, który oczyszcza, odświeża i nawilża skórę, przywracając jej naturalny blask.', price: `od ${priceOf('Oczyszczanie wodorowe')}`, image: 'oczyszczanie-wodorowe-przed-po.jpg', alt: 'Oczyszczanie wodorowe, przed i po' },
  { name: 'Peeling chemiczny – przebarwienia', text: 'Indywidualnie dobrana terapia kwasowa wspierająca pielęgnację skóry z przebarwieniami i nierównym kolorytem.', price: priceOf('Peeling chemiczny'), image: 'peeling-chemiczny-bez-rozmycia.jpg', alt: 'Peeling chemiczny na przebarwienia, przed i po', square: true },
];

export const treatments = [
  { name: 'Mezoterapia mikroigłowa', text: 'Zabieg stymulujący naturalne procesy regeneracyjne skóry, wspierający poprawę jej jędrności, elastyczności i struktury.', price: priceOf('Mezoterapia mikroigłowa z retinolem lub ampułką') },
  { name: 'Mezoterapia igłowa', text: 'Zabieg ukierunkowany na poprawę nawilżenia i kondycji skóry. Preparaty dobierane są indywidualnie do potrzeb oraz obszaru zabiegowego, po odpowiedniej kwalifikacji.', price: priceOf('Mezoterapia igłowa') },
  { name: 'Zabieg bankietowy', text: 'Idealne przygotowanie skóry przed ważnym wydarzeniem. Pielęgnacja ukierunkowana na nawilżenie, rozświetlenie i świeży wygląd cery.', price: priceOf('Zabieg bankietowy') },
  { name: 'Presoterapia – drenaż limfatyczny', text: 'Zabieg wykorzystujący kontrolowany ucisk pneumatyczny, wspierający przepływ limfy oraz pomagający zmniejszyć uczucie ciężkości nóg.', price: priceOf('Presoterapia – drenaż limfatyczny') },
];

export const faq = faqEntries.map((f) => ({ q: f.q, a: f.a.replaceAll('{phone}', contact.phone) }));
