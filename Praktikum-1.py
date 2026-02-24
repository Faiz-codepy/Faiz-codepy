"""
============================================================
PRAKTIKUM 1.1: Implementasi ADT Counter (Dasar)
============================================================
Nama  : Muh. Faizubaidillah H.
NIM   : 10251018
Kelas : B

Instruksi: 
1. Implementasikan setiap method berdasarkan flowchart
2. Jalankan test cases untuk memastikan implementasi benar
3. SIMPAN FILE INI - akan dikembangkan di Tugas Terstruktur
============================================================
"""

class Counter:
    def __init__(self):
        """Inisialisasi counter dengan nilai 0"""
        # TODO: Implementasikan
        pass
    
    def increment(self):
        """Menambah nilai counter sebesar 1"""
        # TODO: Implementasikan berdasarkan flowchart INCREMENT
        pass
    
    def decrement(self):
        """Mengurangi nilai counter sebesar 1 (minimal 0)"""
        # TODO: Implementasikan berdasarkan flowchart DECREMENT
        pass
    
    def reset(self):
        """Mengatur nilai counter kembali ke 0"""
        # TODO: Implementasikan
        pass
    
    def get_value(self):
        """Mengembalikan nilai counter saat ini"""
        # TODO: Implementasikan
        pass


# === TEST CASES ===
if __name__ == "__main__":
    print("=" * 50)
    print("TEST ADT COUNTER (DASAR)")
    print("=" * 50)
    
    counter = Counter()
    
    # Test 1: Initial value
    assert counter.get_value() == 0, "GAGAL: Nilai awal harus 0"
    print("✓ Test 1 PASSED: Nilai awal = 0")
    
    # Test 2: Increment
    counter.increment()
    counter.increment()
    counter.increment()
    assert counter.get_value() == 3, "GAGAL: Setelah 3x increment harus 3"
    print("✓ Test 2 PASSED: Setelah 3x increment = 3")
    
    # Test 3: Decrement
    counter.decrement()
    assert counter.get_value() == 2, "GAGAL: Setelah decrement harus 2"
    print("✓ Test 3 PASSED: Setelah decrement = 2")
    
    # Test 4: Reset
    counter.reset()
    assert counter.get_value() == 0, "GAGAL: Setelah reset harus 0"
    print("✓ Test 4 PASSED: Setelah reset = 0")
    
    # Test 5: Decrement tidak boleh negatif
    counter.decrement()
    assert counter.get_value() == 0, "GAGAL: Nilai tidak boleh negatif"
    print("✓ Test 5 PASSED: Nilai tidak negatif")
    
    print("=" * 50)
    print("🎉 SEMUA TEST PASSED!")
    print("=" * 50)