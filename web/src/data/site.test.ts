import { describe, expect, it } from 'vitest';
import { faq, priceOf, site } from './site';

describe('site data', () => {
  it('reads prices from the price list', () => {
    expect(priceOf('Lifting rzęs')).toBe('120 zł');
  });

  it('fails the build when a price is missing', () => {
    expect(() => priceOf('Terapia, której nie ma')).toThrow('pricing.json');
  });

  it('fills the phone number into the FAQ', () => {
    expect(faq.some((f) => f.a.includes(site.phone))).toBe(true);
    expect(faq.some((f) => f.a.includes('{phone}'))).toBe(false);
  });
});
