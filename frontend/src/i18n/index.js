import { createI18n } from 'vue-i18n';
import en from './locales/en';
import zh from './locales/zh';
import ja from './locales/ja';
import fr from './locales/fr';

const messages = {
  en,
  zh,
  ja,
  fr
};

// Detect browser language
const getBrowserLocale = () => {
  const navigatorLocale = navigator.languages !== undefined
    ? navigator.languages[0]
    : navigator.language;
  
  if (!navigatorLocale) return 'en';
  
  const lang = navigatorLocale.split('-')[0];
  return messages[lang] ? lang : 'en';
};

// Get saved language or detect
const savedLocale = localStorage.getItem('locale');
const locale = savedLocale && messages[savedLocale] ? savedLocale : getBrowserLocale();

const i18n = createI18n({
  legacy: false, // Use Composition API
  locale: locale,
  fallbackLocale: 'en',
  messages,
});

export default i18n;
