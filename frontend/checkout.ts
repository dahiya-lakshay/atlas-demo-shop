export class CheckoutSession {
  async submitOrder(orderId: string): Promise<boolean> {
    return Boolean(orderId);
  }
}
