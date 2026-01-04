class DocumentTimeline:
    def __init__(self, documents):
        self.documents = documents

    def pairs(self):
        """
        Yield (prev_doc, curr_doc) pairs
        """
        for i in range(1, len(self.documents)):
            yield self.documents[i - 1], self.documents[i]
