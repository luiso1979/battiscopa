// Le case in cui si corre, nell'ordine in cui si vedono nel menu.
import casa from './mappe/casa.js';
import loft from './mappe/loft.js';
import cantiere from './mappe/cantiere.js';
import villetta from './mappe/villetta.js';
import casale from './mappe/casale.js';
import baita from './mappe/baita.js';
import villa from './mappe/villa.js';
export const MAPPE = [casa, loft, villetta, casale, cantiere, baita, villa];
// descrizione completa di una casa: il modulo in mappe/ piu cio che la pipeline ha scritto in casa.json (info)
export const unisci = (M, J) => ({ ...J.info, ...M, J });
