class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = 'Standard'

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    def earn_points(self, bill_amount):
        earned_points = bill_amount // 10000
        self.__points += earned_points

        upgraded = False

        if self.__points >= 100 and self.__tier != 'VIP':
            self.__tier = 'VIP'
            upgraded = True

        return earned_points, upgraded

    def redeem_points(self, points_to_use):
        if points_to_use <= 0 or points_to_use > self.__points:
            return False, 0

        self.__points -= points_to_use

        return (
            True,
            points_to_use * MemberCard.point_value_vnd
        )

    @classmethod
    def update_point_value(cls, new_value):
        if new_value > 0:
            cls.point_value_vnd = new_value
            return True
        return False

    @staticmethod
    def is_valid_card_id(card_id):
        return (
            len(card_id) == 4
            and card_id.startswith('RC')
            and card_id[2:].isdigit()
        )


cards_database = [
    MemberCard('RC01', 'Nguyen Van A'),
    MemberCard('RC02', 'Tran Thi B')
]

cards_database[0].earn_points(1500000)
cards_database[1].earn_points(200000)


def find_card(card_id):
    for card in cards_database:
        if card.card_id == card_id:
            return card
    return None


def show_cards():
    if not cards_database:
        print('Chưa có thẻ thành viên nào.')
        return

    for index, card in enumerate(cards_database, start=1):
        print(
            f'{index}. Mã: {card.card_id} | '
            f'Tên: {card.name} | '
            f'Điểm: {card.points} | '
            f'Hạng: {card.tier}'
        )


def register_card():
    print('\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---')

    card_id = input('Nhập mã thẻ: ').strip()

    if find_card(card_id):
        print('\nMã thẻ đã tồn tại trong hệ thống!')
        print('Vui lòng kiểm tra lại.')
        return

    if not MemberCard.is_valid_card_id(card_id):
        print('\nMã thẻ không hợp lệ!')
        return

    name = input('Nhập tên khách hàng: ').strip()

    card = MemberCard(card_id, name)
    cards_database.append(card)

    print('\nĐăng ký thẻ thành viên thành công!')
    print(f'Mã thẻ: {card.card_id}')
    print(f'Tên khách hàng: {card.name}')
    print(f'Điểm ban đầu: {card.points}')
    print(f'Hạng thẻ: {card.tier}')


def earn_points():
    print('\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---')

    card_id = input('Nhập mã thẻ: ').strip()

    card = find_card(card_id)

    if not card:
        print('Không tìm thấy thẻ thành viên!')
        return

    try:
        bill_amount = int(
            input('Nhập tổng tiền hóa đơn: ')
        )

        if bill_amount <= 0:
            raise ValueError

    except ValueError:
        print('Hóa đơn không hợp lệ!')
        return

    earned_points, upgraded = card.earn_points(
        bill_amount
    )

    print(f'\nKhách hàng: {card.name}')
    print(f'Hóa đơn: {bill_amount:,} VNĐ')
    print(f'Số điểm được tích: {earned_points}')
    print(f'Tổng điểm hiện tại: {card.points}')

    if upgraded:
        print(
            '\nChúc mừng! Khách hàng đã được '
            'nâng hạng lên VIP.'
        )

    print(f'Hạng thẻ hiện tại: {card.tier}')


def redeem_points():
    print('\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---')

    card_id = input('Nhập mã thẻ: ').strip()

    card = find_card(card_id)

    if not card:
        print('Không tìm thấy thẻ thành viên!')
        return

    try:
        points_to_use = int(
            input('Nhập số điểm muốn sử dụng: ')
        )
    except ValueError:
        print('Số điểm không hợp lệ!')
        return

    success, discount = card.redeem_points(
        points_to_use
    )

    if success:
        print(f'\nĐã trừ {points_to_use} điểm.')
        print(
            f'Khách hàng được giảm giá '
            f'{discount:,} VNĐ vào hóa đơn!'
        )
        print(f'Số điểm còn lại: {card.points}')
        print(f'Hạng thẻ hiện tại: {card.tier}')
    else:
        print('\nKhông thể đổi điểm!')
        print(
            'Số điểm muốn sử dụng vượt quá '
            'số điểm hiện có.'
        )
        print(
            f'Điểm hiện tại của khách: '
            f'{card.points}'
        )
        print('Điểm cũ được giữ nguyên:')
        print(
            f'Số điểm sau giao dịch: '
            f'{card.points}'
        )


def update_point_value():
    print(
        '\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---'
    )

    print(
        f'Tỷ giá hiện tại: '
        f'1 điểm = {MemberCard.point_value_vnd:,} VNĐ'
    )

    try:
        new_value = int(
            input(
                'Nhập tỷ giá mới cho 1 điểm: '
            )
        )
    except ValueError:
        print('Tỷ giá không hợp lệ!')
        return

    if MemberCard.update_point_value(new_value):
        print('\nCập nhật tỷ giá thành công!')
        print(
            f'Tỷ giá mới: '
            f'1 điểm = '
            f'{MemberCard.point_value_vnd:,} VNĐ'
        )
    else:
        print('Tỷ giá không hợp lệ!')


while True:
    print('''
===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====
1. Xem danh sách thẻ thành viên
2. Đăng ký thẻ mới
3. Khách mua hàng (Tích điểm)
4. Khách dùng điểm (Đổi ưu đãi)
5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)
6. Thoát chương trình
======================================================
''')

    choice = input('Chọn chức năng (1-6): ' ).strip()

    match choice:
        case '1':
            show_cards()

        case '2':
            register_card()

        case '3':
            earn_points()

        case '4':
            redeem_points()

        case '5':
            update_point_value()

        case '6':
            print('Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!')
            break

        case _:
            print('Lựa chọn không hợp lệ!')