import type { Text } from '@/i18n';

export const site = {
  name: 'Valeria Conde',
  url: 'https://valeriaconde.com',
  description: 'Software engineer, lawyer, writer, reader, tennis player, & friend.',
  /**
   * Private visit stats (goatcounter.com, no cookies). Your site code: the "val" in val.goatcounter.com.
   * Leave empty to turn counting off. Only the live site counts, not `npm run dev`.
   */
  goatcounter: 'valeriacondecom',
};

/** `es` is the Spanish name, shown in the menu and footer on the Spanish site. */
export type NavLink = { label: string; es?: string; href: string };

/** The links always shown in the menu bar. */
export const nav: NavLink[] = [
  { label: 'Home', es: 'Inicio', href: '/' },
  { label: 'About', es: 'Sobre mí', href: '/about' },
  { label: 'Wish list', href: '/presents' },
  { label: 'Contact', es: 'Contacto', href: '/contact' },
];

/** The links inside the "More" dropdown, after the ones above. */
export const moreNav: NavLink[] = [
  // Hidden for now: to bring Code back, rename src/pages/_projects.astro to projects.astro and uncomment.
  // { label: 'Code', href: '/projects' },
  { label: 'Date ideas', href: '/date-ideas' },
  { label: 'Lists', es: 'Listas', href: '/lists' },
  { label: 'Memes', href: '/memes' },
  { label: 'Travel', href: '/travel' },
  { label: 'Recommendations', es: 'Recomendaciones', href: '/recommendations' },
];

/** The EN/ES switch in the menu bar. The Spanish pages still exist at /es/… while it's hidden. */
export const showLanguageSwitch = false;

/** The words that cycle through the homepage hero. */
export const roles: Text[] = [
  { en: 'software engineer', es: 'ingeniera' },
  { en: 'lawyer', es: 'abogada' },
  { en: 'writer', es: 'escritora' },
  { en: 'reader', es: 'lectora' },
  { en: 'tennis player', es: 'tenista' },
  { en: 'friend', es: 'amiga' },
];

/** Links shown under "Elsewhere". One with an empty `href` stays hidden until it has one. */
const allSocials = [
  { label: 'GitHub', href: 'https://github.com/valeriaconde' },
  { label: 'LinkedIn', href: 'https://www.linkedin.com/in/valeriaconde' },
  { label: 'Instagram', href: 'https://www.instagram.com/coooonde/' },
  { label: 'Goodreads', href: 'https://www.goodreads.com/user/show/15983942-val' },
  { label: 'Letterboxd', href: 'https://letterboxd.com/princessval/' },
];
export const socials = allSocials.filter((s) => s.href);
