#print('Hello from repo!')

# Импорт load_dotenv.
from dotenv import load_dotenv 

# Импорт библиотеки для работы с окружением.
import os  

# Загрузка переменных из .env
load_dotenv(dotenv_path='env.env')

# Теперь переменные доступны через os.environ
secret_key = os.getenv('AUTHOR')

print(secret_key)