class Cart:
    def __init__(self):
        # 각 상품은 [이름, 가격, 수량] 형태로 저장합니다.
        self.items = []

    def add_item(self, name, price, quantity=1):
        """상품을 장바구니에 담습니다."""
        self.items.append([name, price, quantity])

    def remove_item(self, name):
        """이름이 같은 상품을 장바구니에서 뺍니다."""
        for item in self.items:
            if item[0] == name:
                self.items.remove(item)
                return True
        return False

    def show_items(self):
        """장바구니 목록을 출력합니다."""
        print("장바구니 목록")
        if not self.items:
            print("장바구니가 비어 있습니다.")
            return

        for name, price, quantity in self.items:
            print(f"{name}: {price:,}원 × {quantity}개 = {price * quantity:,}원")

    def calculate_total(self):
        """상품별 가격과 수량을 곱해 합계를 계산합니다."""
        total = 0
        for name, price, quantity in self.items:
            total += price * quantity
        return total


if __name__ == "__main__":
    cart = Cart()
    cart.add_item("우유", 2900, 2)
    cart.add_item("계란", 6500, 1)
    cart.add_item("사과", 1200, 5)

    cart.remove_item("사과")
    cart.show_items()
    print(f"합계: {cart.calculate_total():,}원")
