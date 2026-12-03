class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        gesehen = []  # Hier speichern wir bereits gesehene Zahlen
        
        for i in nums:
            # 1. Prüfe, ob i schon in 'gesehen' ist -> wenn ja, sofort True returnen
            if i in gesehen:
                return True
            gesehen.append(i)
            
        # 3. Wenn die Schleife komplett durchläuft, gab es keine Duplikate -> False returnen
        return False