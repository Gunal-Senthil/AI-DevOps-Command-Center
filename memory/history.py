class MemoryHistory:

    def __init__(self):

        self.history = []

    # =====================================================
    # Save Conversation
    # =====================================================

    def add(self, question, plan, result):

        self.history.append({
            "question": question,
            "plan": plan,
            "result": result
        })

    # =====================================================
    # Last Interaction
    # =====================================================

    def last(self):

        if not self.history:
            return None

        return self.history[-1]

    # =====================================================
    # Complete History
    # =====================================================

    def all(self):

        return self.history

    # =====================================================
    # Clear History
    # =====================================================

    def clear(self):

        self.history.clear()