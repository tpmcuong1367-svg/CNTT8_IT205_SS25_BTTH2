class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email, password):
        self.email = email
        self.__password = password  
        self.__plan = "Basic"       
        self.profiles = []

    @property
    def password(self):
        """Trả về giá trị ẩn danh khi truy cập mật khẩu."""
        return "********"

    @password.setter
    def password(self, new_password):
        """Kiểm tra độ dài trước khi gán mật khẩu mới."""
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    @property
    def plan(self):
        """Chỉ cho phép đọc gói cước."""
        return self.__plan

    @staticmethod
    def validate_email(email):
        """Kiểm tra định dạng email cơ bản."""
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit):
        """Cập nhật giới hạn profile toàn hệ thống."""
        cls.max_profiles = new_limit

    def add_profile(self, profile_name):
        """Thêm profile nếu chưa vượt quá giới hạn."""
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
        else:
            self.profiles.append(profile_name)
            print(f"Đã thêm profile: {profile_name}")

    def upgrade_plan(self, new_plan):
        """Nâng cấp gói cước hợp lệ."""
        allowed_plans = ["Basic", "Standard", "Premium"]
        if new_plan in allowed_plans:
            self.__plan = new_plan
            print(f"Nâng cấp thành công lên gói: {new_plan}")
        else:
            print("Gói cước không hợp lệ!")

    def display_info(self):
        """Hiển thị thông tin tài khoản."""
        print(f"\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước: {self.plan}")
        print(f"Profiles: {', '.join(self.profiles) if self.profiles else 'Chưa có'}")

def main():
    current_account = None
    
    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix")
        print("6. Thoát chương trình")
        choice = input("Chọn chức năng (1-6): ")

        if choice == '1':
            email = input("Nhập Email: ")
            if not NetflixAccount.validate_email(email):
                print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                continue
            password = input("Nhập mật khẩu (tối thiểu 6 ký tự): ")
            try:
                current_account = NetflixAccount(email, password)
                # Kích hoạt setter để kiểm tra độ dài
                current_account.password = password 
                print("Đăng ký thành công!")
            except ValueError as e:
                print(f"Lỗi: {e}")
                current_account = None

        elif choice in ['2', '3', '4']:
            if not current_account:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                continue
            
            if choice == '2':
                current_account.display_info()
            elif choice == '3':
                name = input("Nhập tên Profile mới: ")
                current_account.add_profile(name)
            elif choice == '4':
                new_p = input("Chọn gói (Basic/Standard/Premium): ")
                current_account.upgrade_plan(new_p)

        elif choice == '5':
            try:
                limit = int(input("Nhập giới hạn Profile mới: "))
                NetflixAccount.update_max_profiles(limit)
                print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {limit}")
            except ValueError:
                print("Số lượng không hợp lệ!")

        elif choice == '6':
            print("Tạm biệt!")
            break
main()