export class CurrencyFormatter {
  format(amount) {
    return `$${Number(amount).toFixed(2)}`;
  }
}
