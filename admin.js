// Функции для команды служения

// Открыть форму добавления события
function openEventForm() {
    const eventData = {
        title: prompt("Название события:"),
        date: prompt("Дата и время (например: 7 ноября, пятница · 19:00):"),
        location: prompt("Место:"),
        type: prompt("Тип (service/prayer/homegroup):")
    };

    if (eventData.title && eventData.date && eventData.location) {
        if (confirm(`Добавить событие?\n${eventData.title}\n${eventData.date}\n${eventData.location}`)) {
            // Здесь будет отправка на сервер
            alert("Событие добавлено!");
            location.reload();
        }
    }
}

// Сделать рассылку
function sendBroadcast() {
    const message = prompt("Сообщение для рассылки:");
    if (message) {
        if (confirm(`Отправить это сообщение всем участникам?\n\n"${message}"`)) {
            // Здесь будет отправка через бота
            alert("Рассылка отправлена!");
        }
    }
}

// Показать участников
function showUsers() {
    // Заглушка - в реальности будет запрос к API
    alert("Функция 'Участники' в разработке. Скоро вы сможете видеть всех подключившихся!");
}

// Показать аналитику
function showAnalytics() {
    // Заглушка - в реальности будет статистика
    const stats = `
Статистика служения:

📊 Участников: 47
🎯 Активных: 23
📅 Событий в месяце: 12
🙏 Молитвенных нужд: 8

Топ активных участников:
1. Анна (24 балла)
2. Михаил (18 баллов)
3. Екатерина (15 баллов)
    `;
    alert(stats);
}

// QR-регистрация (для будущего)
function generateQR(eventId) {
    alert(`QR-код для события ${eventId} сгенерирован!\n(функция в разработке)`);
}

// Подсчёт посещаемости
function trackAttendance(eventId) {
    alert(`Отслеживание посещаемости для события ${eventId}\n(функция в разработке)`);
}