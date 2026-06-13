import json
from pathlib import Path

TRANSLATIONS = {
    "zh_CN": {
        "lang_name": "简体中文",
        # 登录器
        "login_title": "授权",
        "login_header": "登录账号",
        "login_username_placeholder": "账号名",
        "login_password_placeholder": "密码",
        "login_button": "登录",
        "login_register": "注册",
        "login_forgot_password": "忘记密码？",
        "login_logging_in": "登录中...",
        "login_error_title": "错误",
        "login_error_enter_credentials": "请输入账号名和密码",
        "login_timeout": "超时。请检查服务器连接。",
        "login_connection_refused": "无法连接到服务器。服务器不可用。",
        "login_connection_error": "连接服务器错误。请检查网络连接。",
        "login_auth_error_title": "授权错误",
        # 下载对话框
        "download_title": "客户端下载",
        "download_preparing": "准备下载...",
        "download_speed": "速度：{speed}",
        "download_remaining": "剩余：{time}",
        "download_pause": "暂停",
        "download_resume": "继续",
        "download_cancel": "取消",
        "download_finished": "下载完成",
        "download_error": "错误：{message}",
        # 主窗口
        "window_title": "WoW 3.3.5 启动器",
        "nav_news": "新闻",
        "nav_ranking": "排名",
        "status_server": "服务器状态",
        "status_online": "在线",
        "status_offline": "不可用",
        "players_online": "在线玩家",
        "version": "版本",
        "news_section": "新闻",
        "news_main_title": "新赛季开启",
        "news_main_text": "全新赛季竞技场，升级评级系统与奖励！",
        "news_update_title": "3.3.5a 更新",
        "news_update_text": "更改与改进列表...",
        "news_update_tag": "更新",
        "news_arena_title": "竞技场锦标赛",
        "news_arena_text": "锦标赛注册即将开始...",
        "news_arena_tag": "活动",
        "news_more": "详情 →",
        "tray_play": "游戏",
        "tray_restore": "恢复",
        "tray_exit": "退出",
        "tray_tooltip": "WoW 3.3.5 启动器",
        "btn_select_folder": "选择文件夹",
        "btn_download_client": "下载客户端",
        "btn_play": "游戏",
        "btn_loading": "下载中...",
        "btn_login": "登录",
        "account_prefix": "账号：",
        "menu_logout": "退出",
        "menu_login": "登录",
        # 设置
        "settings_title": "设置",
        "tab_game": "游戏",
        "tab_graphics": "图形",
        "tab_addons": "插件",
        "tab_language": "语言",
        "btn_save": "保存",
        "btn_cancel": "取消",
        "btn_browse": "浏览",
        "settings_saved": "设置已保存",
        "game_path": "游戏路径：",
        "realmlist": "Realm列表：",
        "launch_options": "启动参数：",
        "runner": "模拟器：",
        "wineprefix": "WINEPREFIX：",
        "resolution": "分辨率：",
        "graphics_quality": "画质：",
        "fullscreen": "全屏",
        "quality_low": "低",
        "quality_medium": "中",
        "quality_high": "高",
        "quality_very_high": "非常高",
        "addons_placeholder": "插件列表将在下次更新中发布",
        "settings_language": "语言：",
        # 消息
        "msg_invalid_game_path": "游戏路径无效。请检查设置。",
        "msg_launch_failed": "无法启动游戏。请检查设置和游戏文件。",
        "msg_download_error_title": "下载错误",
        "msg_client_not_found_title": "客户端未找到",
        "msg_client_not_found_text": "指定文件夹未找到WoW客户端。保存设置后，将提示您下载。",
        "msg_download_question": "指定文件夹未找到WoW客户端。要下载吗？",
        "msg_select_game_folder": "选择游戏文件夹",
        "msg_select_wineprefix": "选择WINEPREFIX",
        "msg_select_folder": "选择文件夹",
        "msg_linux_settings": "Linux 设置",
        "msg_windowed_mode": "窗口模式",
        "msg_realmlist_error": "无法更新 realmlist.wtf",
        "msg_unknown_runner": "未知模拟器: {runner}",
        "msg_torrent_not_found": "未找到种子文件",
        "msg_insufficient_space": "磁盘空间不足",
        "msg_yes": "是",
        "msg_no": "否",
    },
    "en": {
        "lang_name": "English",
        "login_title": "Authorization",
        "login_header": "Account Login",
        "login_username_placeholder": "Account Name",
        "login_password_placeholder": "Password",
        "login_button": "Login",
        "login_register": "Register",
        "login_forgot_password": "Forgot Password?",
        "login_logging_in": "Logging in...",
        "login_error_title": "Error",
        "login_error_enter_credentials": "Enter account name and password",
        "login_timeout": "Connection timeout. Please check server connection.",
        "login_connection_refused": "Unable to connect to server. Server is unavailable.",
        "login_connection_error": "Server connection error. Check network connection.",
        "login_auth_error_title": "Authorization Error",
        "download_title": "Client Download",
        "download_preparing": "Preparing download...",
        "download_speed": "Speed: {speed}",
        "download_remaining": "Remaining: {time}",
        "download_pause": "Pause",
        "download_resume": "Resume",
        "download_cancel": "Cancel",
        "download_finished": "Download Complete",
        "download_error": "Error: {message}",
        "window_title": "WoW 3.3.5 Launcher",
        "nav_news": "News",
        "nav_ranking": "Ranking",
        "status_server": "SERVER STATUS",
        "status_online": "Online",
        "status_offline": "Offline",
        "players_online": "PLAYERS ONLINE",
        "version": "VERSION",
        "news_section": "News",
        "news_main_title": "New Season Opening",
        "news_main_text": "New arena season with upgraded rating system and rewards!",
        "news_update_title": "3.3.5a Update",
        "news_update_text": "Changelog and improvements...",
        "news_update_tag": "UPDATE",
        "news_arena_title": "Arena Tournament",
        "news_arena_text": "Tournament registration opening soon...",
        "news_arena_tag": "EVENT",
        "news_more": "More →",
        "tray_play": "Play",
        "tray_restore": "Restore",
        "tray_exit": "Exit",
        "tray_tooltip": "WoW 3.3.5 Launcher",
        "btn_select_folder": "Select Folder",
        "btn_download_client": "Download Client",
        "btn_play": "Play",
        "btn_loading": "Downloading...",
        "btn_login": "Login",
        "account_prefix": "Account: ",
        "menu_logout": "Logout",
        "menu_login": "Login",
        "settings_title": "Settings",
        "tab_game": "Game",
        "tab_graphics": "Graphics",
        "tab_addons": "Addons",
        "tab_language": "Language",
        "btn_save": "Save",
        "btn_cancel": "Cancel",
        "btn_browse": "Browse",
        "settings_saved": "Settings Saved",
        "game_path": "Game Path:",
        "realmlist": "Realm List:",
        "launch_options": "Launch Options:",
        "runner": "Runner:",
        "wineprefix": "WINEPREFIX:",
        "resolution": "Resolution:",
        "graphics_quality": "Graphics Quality:",
        "fullscreen": "Fullscreen",
        "quality_low": "Low",
        "quality_medium": "Medium",
        "quality_high": "High",
        "quality_very_high": "Very High",
        "addons_placeholder": "Addon list coming in next update",
        "settings_language": "Language:",
        "msg_invalid_game_path": "Invalid game path. Check settings.",
        "msg_launch_failed": "Failed to launch game. Check settings and game files.",
        "msg_download_error_title": "Download Error",
        "msg_client_not_found_title": "Client Not Found",
        "msg_client_not_found_text": "WoW client not found in specified folder. You will be prompted to download after saving.",
        "msg_download_question": "WoW client not found in specified folder. Want to download it?",
        "msg_select_game_folder": "Select Game Folder",
        "msg_select_wineprefix": "Select WINEPREFIX",
        "msg_select_folder": "Select Folder",
        "msg_linux_settings": "Linux Settings",
        "msg_windowed_mode": "Windowed Mode",
        "msg_realmlist_error": "Failed to update realmlist.wtf",
        "msg_unknown_runner": "Unknown emulator: {runner}",
        "msg_torrent_not_found": "Torrent file not found",
        "msg_insufficient_space": "Insufficient disk space",
        "msg_client_not_found": "Game client not found in specified directory\n\nYou need to download the client first",
        "msg_yes": "Yes",
        "msg_no": "No",
    },
    "ru": {
        "lang_name": "Русский",
        "login_title": "Авторизация",
        "login_header": "Вход в аккаунт",
        "login_username_placeholder": "Имя аккаунта",
        "login_password_placeholder": "Пароль",
        "login_button": "Войти",
        "login_register": "Регистрация",
        "login_forgot_password": "Забыли пароль?",
        "login_logging_in": "Вход...",
        "login_error_title": "Ошибка",
        "login_error_enter_credentials": "Введите имя аккаунта и пароль",
        "login_timeout": "Превышено время ожидания. Проверьте подключение к серверу.",
        "login_connection_refused": "Не удалось подключиться к серверу. Сервер недоступен.",
        "login_connection_error": "Ошибка подключения к серверу. Проверьте сетевое подключение.",
        "login_auth_error_title": "Ошибка авторизации",
        "download_title": "Загрузка клиента",
        "download_preparing": "Подготовка к загрузке...",
        "download_speed": "Скорость: {speed}",
        "download_remaining": "Осталось: {time}",
        "download_pause": "Пауза",
        "download_resume": "Продолжить",
        "download_cancel": "Отмена",
        "download_finished": "Загрузка завершена",
        "download_error": "Ошибка: {message}",
        "window_title": "WoW 3.3.5 Launcher",
        "nav_news": "Новости",
        "nav_ranking": "Рейтинг",
        "status_server": "СТАТУС СЕРВЕРА",
        "status_online": "Онлайн",
        "status_offline": "Недоступен",
        "players_online": "ИГРОКОВ ОНЛАЙН",
        "version": "ВЕРСИЯ",
        "news_section": "НОВОСТИ",
        "news_main_title": "Открытие нового сезона",
        "news_main_text": "Встречайте новый сезон арены с обновленной системой рейтинга и наградами!",
        "news_update_title": "Обновление 3.3.5a",
        "news_update_text": "Список изменений и улучшений в новой версии...",
        "news_update_tag": "ОБНОВЛЕНИЕ",
        "news_arena_title": "Турнир на арене",
        "news_arena_text": "Регистрация на турнир начинается через...",
        "news_arena_tag": "СОБЫТИЕ",
        "news_items_title": "Новые предметы",
        "news_items_text": "В магазине появились новые предметы...",
        "news_items_tag": "МАГАЗИН",
        "news_more": "Подробнее →",
        "tray_play": "Играть",
        "tray_restore": "Восстановить",
        "tray_exit": "Выйти",
        "tray_tooltip": "WoW 3.3.5 Launcher",
        "btn_select_folder": "Выбрать папку",
        "btn_download_client": "Скачать клиент",
        "btn_play": "Играть",
        "btn_loading": "Загрузка...",
        "btn_login": "Войти",
        "account_prefix": "Аккаунт: ",
        "menu_logout": "Выйти",
        "menu_login": "Войти",
        "settings_title": "Настройки",
        "tab_game": "Игра",
        "tab_graphics": "Графика",
        "tab_addons": "Аддоны",
        "tab_language": "Язык",
        "btn_save": "Сохранить",
        "btn_cancel": "Отмена",
        "btn_browse": "Обзор",
        "settings_saved": "Настройки сохранены",
        "game_path": "Путь к игре:",
        "realmlist": "Реалм-лист:",
        "launch_options": "Параметры запуска:",
        "runner": "Эмулятор:",
        "wineprefix": "WINEPREFIX:",
        "resolution": "Разрешение:",
        "graphics_quality": "Качество графики:",
        "fullscreen": "Полноэкранный режим",
        "quality_low": "Низкое",
        "quality_medium": "Среднее",
        "quality_high": "Высокое",
        "quality_very_high": "Очень высокое",
        "addons_placeholder": "Список аддонов появится в следующем обновлении",
        "settings_language": "Язык:",
        "msg_invalid_game_path": "Неверный путь к игре. Проверьте настройки.",
        "msg_launch_failed": "Не удалось запустить игру. Проверьте настройки и файлы игры.",
        "msg_download_error_title": "Ошибка загрузки",
        "msg_client_not_found_title": "Клиент не найден",
        "msg_client_not_found_text": "В указанной папке не найден клиент WoW. После сохранения настроек вам будет предложено скачать его.",
        "msg_download_question": "В указанной папке не найден клиент WoW. Хотите скачать его?",
        "msg_select_game_folder": "Выберите папку с игрой",
        "msg_select_wineprefix": "Выберите WINEPREFIX",
        "msg_select_folder": "Выберите папку",
        "msg_linux_settings": "Настройки для Linux",
        "msg_windowed_mode": "Оконный режим",
        "msg_realmlist_error": "Не удалось обновить realmlist.wtf",
        "msg_unknown_runner": "Неизвестный эмулятор: {runner}",
        "msg_torrent_not_found": "Торрент файл не найден",
        "msg_insufficient_space": "Недостаточно свободного места",
        "msg_client_not_found": "Клиент игры не найден в указанной директории\n\nВам необходимо сначала скачать клиент",
        "msg_yes": "Да",
        "msg_no": "Нет",
    },
}

DEFAULT_LANGUAGE = "zh_CN"
SETTINGS_FILE = Path("config/settings.json")


class translations:
    """Multi-language translation manager"""
    _current_language = DEFAULT_LANGUAGE

    @classmethod
    def t(cls, key, **kwargs):
        """Get translated string by key"""
        lang = cls._current_language
        if lang not in TRANSLATIONS:
            lang = DEFAULT_LANGUAGE
        text = TRANSLATIONS[lang].get(key, key)
        if kwargs:
            text = text.format(**kwargs)
        return text

    @classmethod
    def set_language(cls, language):
        """Switch language"""
        if language in TRANSLATIONS:
            cls._current_language = language
            cls.save_language(language)

    @classmethod
    def current_language(cls):
        """Get current language code"""
        return cls._current_language

    @classmethod
    def available_languages(cls):
        """Get list of available languages"""
        return list(TRANSLATIONS.keys())

    @classmethod
    def load_language(cls):
        """Load language from settings"""
        try:
            if SETTINGS_FILE.exists():
                with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                    settings = json.load(f)
                lang = settings.get("language", DEFAULT_LANGUAGE)
                if lang in TRANSLATIONS:
                    cls._current_language = lang
                    return lang
        except Exception:
            pass
        cls._current_language = DEFAULT_LANGUAGE
        return DEFAULT_LANGUAGE

    @classmethod
    def save_language(cls, language=None):
        """Save language to settings"""
        if language is None:
            language = cls._current_language
        try:
            settings = {}
            if SETTINGS_FILE.exists():
                with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                    settings = json.load(f)
            settings["language"] = language
            with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
                json.dump(settings, f, ensure_ascii=False, indent=4)
        except Exception:
            pass

    @classmethod
    def lang_name(cls, language=None):
        """Get display name of a language"""
        if language is None:
            language = cls._current_language
        return TRANSLATIONS.get(language, {}).get("lang_name", language)