class media:
    def __init__ (self):
        self.password = ''
        self.user_name = ''
        self.loggin = False
        self.menu()
    
    print('Welcome to the system !!')
    print('Press 1 to sing up')
    print('Press 2 for login')
    print('Press 3 for write post')
    print('Press 4 for send message to your friend')
    print('Press anything else will be considered as exit')

    def menu(self):
        n = input('Enter your choice: ')
        if n == '1':
            self.sing_up()
        elif n == '2':
            self.login()
        elif n == '3':
            self.write_post()
        elif n == '4':
            self.send_message()
        else:
            exit()
    
    def sing_up(self):
        user = input('Enter your email here:')
        pwd = input('Enter your password here:')
        self.user_name = user
        self.password = pwd
        self.menu()

    def login(self):
        if self.user_name == '' and self.password == '':
            print('You need to sign up first')
            self.menu()
        user = input('Enter your email here:')
        pwd = input('Enter your password here:')
        if user == self.user_name and pwd == self.password:
            self.loggin = True
            print('You are logged in successfully')
            self.menu()
        else:
            print('Invalid credentials, please try again')
            self.menu()

    def write_post(self):
        if self.loggin == True:
            post = input('Write your post message here:')
            print(f'Your post: {post} has been posted successfully')
            self.menu()
        else:
            print('You need to login first')
            self.menu()

    def send_message(self):
        if self.loggin == True:
            message = input('Write your message here:')
            frd = input('Enter your friend name:')
            print(f'Your message: {message} has been sent to {frd} successfully')
            self.menu()
        else:
            print('You need to login first')
            self.menu()

admin = media()