import { describe, expect, it } from 'vitest';
import { format, recent, MAX_HISTORY_CHARS, MAX_MESSAGES, type Turn } from './chat';

const links = {
  facebook: 'https://www.facebook.com/salon',
  instagram: 'https://www.instagram.com/salon',
  phone: '789 324 044',
  tel: 'tel:+48789324044',
};

const render = (text: string) => {
  const el = document.createElement('div');
  format(el, text, links);
  return el;
};

const hrefs = (el: HTMLElement) => [...el.querySelectorAll('a')].map((a) => a.getAttribute('href'));

const conversation = (count: number, content = 'x'): Turn[] =>
  Array.from({ length: count }, (_, i) => ({ role: i % 2 ? 'assistant' : 'user', content }));

describe('recent', () => {
  it('keeps the newest messages and starts with the user', () => {
    const turns = conversation(13);
    const kept = recent(turns);

    expect(kept.length).toBeLessThanOrEqual(MAX_MESSAGES);
    expect(kept[0].role).toBe('user');
    expect(kept.at(-1)).toBe(turns.at(-1));
  });

  it('drops old messages until the history fits', () => {
    const kept = recent(conversation(9, 'x'.repeat(3000)));

    expect(kept.reduce((sum, t) => sum + t.content.length, 0)).toBeLessThanOrEqual(MAX_HISTORY_CHARS);
    expect(kept[0].role).toBe('user');
  });

  it('never drops the only message', () => {
    expect(recent(conversation(1, 'x'.repeat(MAX_HISTORY_CHARS + 1)))).toHaveLength(1);
  });
});

describe('format', () => {
  it('builds lists and paragraphs', () => {
    const el = render('Do wyboru:\n- lifting\n- henna\n\n1. umyj\n2) osusz');

    expect([...el.children].map((c) => c.tagName)).toEqual(['P', 'UL', 'OL']);
    expect(el.querySelectorAll('li')).toHaveLength(4);
  });

  it('turns the phone number into a call link with or without spaces', () => {
    expect(hrefs(render('Zadzwoń: 789 324 044 lub 789324044'))).toEqual([links.tel, links.tel]);
  });

  it('links a phone number written with non-breaking spaces', () => {
    expect(hrefs(render('Zadzwoń: 789\u202f324\u00a0044'))).toEqual([links.tel]);
  });

  it('links social media names and hides raw addresses and handles', () => {
    const el = render('Napisz na Facebooku lub https://instagram.com/obcy (@odnowa_salonurody_).');

    expect(hrefs(el)).toEqual([links.facebook, links.instagram]);
    expect(el.textContent).toBe('Napisz na Facebooku lub Instagram.');
  });

  it('keeps only the label of a markdown link', () => {
    const el = render('[kliknij](https://evil.example)');

    expect(el.textContent).toBe('kliknij');
    expect(hrefs(el)).toEqual([]);
  });

  it('shows headings and bold text as strong', () => {
    const el = render('## Cennik\nTo **ważne**');

    expect([...el.querySelectorAll('strong')].map((s) => s.textContent)).toEqual(['Cennik', 'ważne']);
  });

  it('never turns model output into markup', () => {
    const text = '<img src=x onerror=alert(1)><script>alert(2)</script>';
    const el = render(text);

    expect(el.querySelector('img, script')).toBeNull();
    expect(el.textContent).toBe(text);
  });
});
