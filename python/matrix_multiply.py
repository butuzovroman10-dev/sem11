import numpy as np
import time
import matplotlib.pyplot as plt

def standard_matrix_multiply(A, B):
    """Стандартное умножение матриц с NumPy"""
    return np.dot(A, B)

def analyze_complexity():
    """Анализ вычислительной сложности"""
    print("=== Анализ вычислительной сложности ===")
    print("Стандартный алгоритм: O(n³)")
    print("Алгоритм Штрассена: O(n^log2(7)) ≈ O(n²·⁸⁰⁷)")
    
    # Визуализация
    n_values = np.arange(1, 101)
    standard_complexity = n_values ** 3
    strassen_complexity = n_values ** np.log2(7)
    
    plt.figure(figsize=(12, 8))
    
    plt.subplot(2, 2, 1)
    plt.plot(n_values, standard_complexity, 'b-', label='O(n³) - Стандартный')
    plt.plot(n_values, strassen_complexity, 'r-', label='O(n²·⁸⁰⁷) - Штрассен')
    plt.xlabel('Размер матрицы (n)')
    plt.ylabel('Вычислительная сложность')
    plt.legend()
    plt.title('Асимптотическая сложность')
    plt.grid(True)
    
    plt.subplot(2, 2, 2)
    plt.loglog(n_values, standard_complexity, 'b-', label='O(n³)')
    plt.loglog(n_values, strassen_complexity, 'r-', label='O(n²·⁸⁰⁷)')
    plt.xlabel('log(n)')
    plt.ylabel('log(Сложность)')
    plt.legend()
    plt.title('Логарифмический масштаб')
    plt.grid(True)
    
    plt.subplot(2, 2, 3)
    ratio = standard_complexity / strassen_complexity
    plt.plot(n_values, ratio, 'g-')
    plt.xlabel('Размер матрицы (n)')
    plt.ylabel('Отношение сложностей')
    plt.title('O(n³) / O(n²·⁸⁰⁷)')
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig('complexity_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()

def benchmark_numpy():
    """Бенчмарк NumPy реализации"""
    print("\n=== Бенчмарк NumPy ===")
    sizes = [64, 128, 256, 512, 1024]
    
    for size in sizes:
        A = np.random.rand(size, size)
        B = np.random.rand(size, size)
        
        start_time = time.time()
        C = standard_matrix_multiply(A, B)
        end_time = time.time()
        
        print(f"Размер {size}x{size}: {end_time - start_time:.6f} сек")

if __name__ == "__main__":
    analyze_complexity()
    benchmark_numpy()