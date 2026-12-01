from database import get_connection


class HistoryManager:

    def create_conversation(self, title):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO conversations(title) VALUES (?)",
            (title,)
        )

        conversation_id = cursor.lastrowid

        conn.commit()
        conn.close()

        return conversation_id

    def list_conversations(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT id, title
            FROM conversations
            ORDER BY id
            """
        )

        rows = cursor.fetchall()

        conn.close()

        return rows

    def save_message(
        self,
        conversation_id,
        role,
        content
    ):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO messages
            (
                conversation_id,
                role,
                content
            )
            VALUES (?, ?, ?)
            """,
            (
                conversation_id,
                role,
                content
            )
        )

        conn.commit()
        conn.close()

    def load_messages(
        self,
        conversation_id
    ):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT role, content
            FROM messages
            WHERE conversation_id = ?
            ORDER BY id
            """,
            (conversation_id,)
        )

        rows = cursor.fetchall()

        conn.close()

        return rows