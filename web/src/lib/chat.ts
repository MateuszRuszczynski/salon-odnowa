export type Links = { facebook: string; instagram: string; phone: string; tel: string };
export type Turn = { role: 'user' | 'assistant'; content: string };

export const MAX_MESSAGES = 10;
export const MAX_MESSAGE_CHARS = 4000;
export const MAX_HISTORY_CHARS = 12000;

export function recent(turns: Turn[]) {
  const kept = turns.slice(-MAX_MESSAGES);
  const length = () => kept.reduce((sum, t) => sum + t.content.length, 0);
  while (kept.length > 1 && (kept[0].role !== 'user' || length() > MAX_HISTORY_CHARS)) kept.shift();
  return kept;
}

function anchor(href: string, text: string, external: boolean) {
  const link = document.createElement('a');
  link.href = href;
  if (external) {
    link.target = '_blank';
    link.rel = 'noopener';
  }
  link.textContent = text;
  return link;
}

function inline(el: HTMLElement, text: string, links: Links) {
  const phone = links.phone.split(' ').join('\\s?');
  const cleaned = text
    .replace(/\s*\(?@?odnowa_salonurody_\)?/gi, '')
    .replace(/\[([^\]]+)\]\([^)]*\)/g, '$1')
    .replace(/https?:\/\/(?:www\.)?(facebook|instagram)\.com\S*?(?=[).,;]?(?:\s|$))/gi, (_, n) => (n.toLowerCase() === 'facebook' ? 'Facebook' : 'Instagram'));
  cleaned.split(new RegExp(`(\\*\\*[^*]+\\*\\*|${phone}|Facebook[a-z]*|Instagram[a-z]*)`)).forEach((part) => {
    if (part.startsWith('**')) {
      const strong = document.createElement('strong');
      inline(strong, part.slice(2, -2), links);
      el.append(strong);
    } else if (/^(Facebook|Instagram)/.test(part)) {
      el.append(anchor(part.startsWith('F') ? links.facebook : links.instagram, part, true));
    } else if (new RegExp(`^${phone}$`).test(part)) {
      el.append(anchor(links.tel, part, false));
    } else {
      el.append(part.replace(/\*([^*\s][^*]*)\*/g, '$1'));
    }
  });
}

export function format(el: HTMLElement, text: string, links: Links) {
  el.replaceChildren();
  let list: HTMLElement | null = null;
  for (const line of text.split('\n').map((l) => l.trim())) {
    const item = line.match(/^(?:([-*•])|\d+[.)])\s+(.*)/);
    if (item) {
      const tag = item[1] ? 'UL' : 'OL';
      if (!list || list.tagName !== tag) {
        list = document.createElement(tag);
        el.append(list);
      }
      const li = document.createElement('li');
      inline(li, item[2], links);
      list.append(li);
    } else if (line && !/^[-*_]{3,}$/.test(line)) {
      list = null;
      const p = document.createElement('p');
      const heading = line.match(/^#+\s*(.*)/);
      inline(p, heading ? `**${heading[1].replaceAll('**', '')}**` : line, links);
      el.append(p);
    }
  }
}
