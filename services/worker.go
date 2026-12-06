package services

func ProcessOrder(orderID string, amount float64) bool {
	return orderID != "" && amount >= 0
}
