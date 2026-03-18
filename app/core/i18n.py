from fastapi import Header
from typing import Optional

MESSAGES = {
    "user_not_found": {
        "ru": "Пользователь не найден",
        "ky": "Колдонуучу табылган жок",
        "en": "User not found",
    },
    "organization_not_found": {
        "ru": "Организация не найдена",
        "ky": "Уюм табылган жок",
        "en": "Organization not found",
    },
    "supplier_not_found": {
        "ru": "Поставщик не найден",
        "ky": "Жеткирүүчү табылган жок",
        "en": "Supplier not found",
    },
    "card_not_found": {
        "ru": "Карта лояльности не найдена",
        "ky": "Берилгендик картасы табылган жок",
        "en": "Loyalty card not found",
    },
    "employee_not_found": {
        "ru": "Сотрудник не найден",
        "ky": "Кызматкер табылган жок",
        "en": "Employee not found",
    },
    "transaction_not_found": {
        "ru": "Транзакция не найдена",
        "ky": "Транзакция табылган жок",
        "en": "Transaction not found",
    },
    "trailer_not_found": {
        "ru": "Прицеп не найден",
        "ky": "Тиркеме табылган жок",
        "en": "Trailer not found",
    },
    "unauthorized": {
        "ru": "Не авторизован",
        "ky": "Уруксат берилген эмес",
        "en": "Unauthorized",
    },
    "invalid_credentials": {
        "ru": "Неверный email или пароль",
        "ky": "Email же сырсөз туура эмес",
        "en": "Invalid email or password",
    },
    "inactive_user": {
        "ru": "Пользователь деактивирован",
        "ky": "Колдонуучу өчүрүлгөн",
        "en": "User is deactivated",
    },
    "forbidden": {
        "ru": "Доступ запрещён",
        "ky": "Кирүүгө уруксат жок",
        "en": "Access forbidden",
    },
    "email_exists": {
        "ru": "Пользователь с таким email уже существует",
        "ky": "Бул email менен колдонуучу буга чейин бар",
        "en": "User with this email already exists",
    },
    "inn_exists": {
        "ru": "Организация с таким ИНН уже существует",
        "ky": "Бул ИНН менен уюм буга чейин бар",
        "en": "Organization with this INN already exists",
    },
    "card_number_exists": {
        "ru": "Карта с таким номером уже существует",
        "ky": "Бул номер менен карта буга чейин бар",
        "en": "Card with this number already exists",
    },
    "owner_must_be_legal": {
        "ru": "Владелец организации должен иметь статус 'Юридическое лицо'",
        "ky": "Уюмдун ээси 'Юридикалык жак' статусуна ээ болушу керек",
        "en": "Organization owner must have 'Legal entity' status",
    },
    "deleted": {
        "ru": "Успешно удалено",
        "ky": "Ийгиликтүү жок кылынды",
        "en": "Successfully deleted",
    },
}


def get_lang(accept_language: Optional[str] = Header(default="ru")) -> str:
    if not accept_language:
        return "ru"
    lang = accept_language.split(",")[0].split("-")[0].lower().strip()
    if lang in ("ru", "ky", "en"):
        return lang
    return "ru"


def t(key: str, lang: str = "ru") -> str:
    msg = MESSAGES.get(key, {})
    return msg.get(lang) or msg.get("ru") or key
