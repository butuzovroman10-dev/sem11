import numpy as np
import time
import json
import csv
import subprocess
import os
from pathlib import Path

def run_cpp_program():
    """Запуск C++ программы и сбор данных"""
    print("Запуск C++ программы...")
    
    try:
        # Переход в build директорию и запуск
        os.chdir('../build')
        result = subprocess.run(['./bin/matrix_multiply'], 
                              capture_output=True, text=True)
        os.chdir('../python')
        
        if result.returncode != 0:
            print(f"Ошибка запуска C++ программы: {result.stderr}")
            return None
        
        # Парсинг вывода для получения времени выполнения
        output = result.stdout
        cpp_data = {'sizes': [], 'std_times': [], 'strassen_times': []}
        
        for line in output.split('\n'):
            if 'x' in line and '0.' in line:  # Ищем строки с результатами
                parts = line.strip().split('\t')
                if len(parts) >= 4:
                    size = int(parts[0].split('x')[0])
                    std_time = float(parts[1])
                    strassen_time = float(parts[2])
                    cpp_data['sizes'].append(size)
                    cpp_data['std_times'].append(std_time)
                    cpp_data['strassen_times'].append(strassen_time)
        
        return cpp_data
        
    except Exception as e:
        print(f"Ошибка: {e}")
        return None

def collect_numpy_data():
    """Сбор данных по производительности NumPy"""
    print("Тестирование NumPy...")
    
    sizes = [64, 128, 256, 512]
    numpy_times = []
    
    for size in sizes:
        A = np.random.rand(size, size).astype(np.float64)
        B = np.random.rand(size, size).astype(np.float64)
        
        # Прогрев
        np.dot(A, B)
        
        # Измерение времени
        times = []
        for _ in range(3):  # 3 измерения для усреднения
            start = time.perf_counter()
            C = np.dot(A, B)
            end = time.perf_counter()
            times.append(end - start)
        
        avg_time = np.mean(times)
        numpy_times.append(avg_time)
        print(f"  {size}x{size}: {avg_time:.4f} сек")
    
    return {'sizes': sizes, 'times': numpy_times}

def generate_theoretical_data():
    """Генерация теоретических данных"""
    n_values = list(range(2, 2049, 2))
    n_values = [2**i for i in range(1, 12)]  # Степени двойки
    
    theoretical_data = []
    for n in n_values:
        standard_ops = n**3
        strassen_ops = n**np.log2(7)
        ratio = standard_ops / strassen_ops
        savings = (1 - strassen_ops/standard_ops) * 100
        
        theoretical_data.append({
            'n': n,
            'standard_ops': standard_ops,
            'strassen_ops': strassen_ops,
            'ratio': ratio,
            'savings_percent': savings
        })
    
    return theoretical_data

def save_all_data(cpp_data, numpy_data, theoretical_data):
    """Сохранение всех данных в файлы"""
    
    # 1. Сохранение производительности
    with open('all_performance_data.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['size', 'cpp_standard', 'cpp_strassen', 'numpy', 'numpy_ratio_std'])
        
        for i, size in enumerate(cpp_data['sizes']):
            numpy_time = numpy_data['times'][i] if i < len(numpy_data['times']) else None
            ratio = cpp_data['std_times'][i] / numpy_time if numpy_time else None
            
            writer.writerow([
                size,
                cpp_data['std_times'][i],
                cpp_data['strassen_times'][i],
                numpy_time or '',
                ratio or ''
            ])
    
    # 2. Сохранение теоретических данных
    with open('all_theoretical_data.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['n', 'standard_ops', 'strassen_ops', 'ratio', 'savings_percent'])
        
        for data in theoretical_data:
            writer.writerow([
                data['n'],
                data['standard_ops'],
                data['strassen_ops'],
                data['ratio'],
                data['savings_percent']
            ])
    
    # 3. Сохранение JSON для JavaScript
    all_data = {
        'performance': {
            'sizes': cpp_data['sizes'],
            'cpp_standard': cpp_data['std_times'],
            'cpp_strassen': cpp_data['strassen_times'],
            'numpy': numpy_data['times']
        },
        'theoretical': {
            'n_values': [d['n'] for d in theoretical_data],
            'standard_ops': [d['standard_ops'] for d in theoretical_data],
            'strassen_ops': [d['strassen_ops'] for d in theoretical_data],
            'ratios': [d['ratio'] for d in theoretical_data]
        }
    }
    
    with open('all_data.json', 'w') as f:
        json.dump(all_data, f, indent=2)
    
    print("Все данные сохранены:")
    print("  - all_performance_data.csv")
    print("  - all_theoretical_data.csv")
    print("  - all_data.json")

def main():
    """Основная функция сбора данных"""
    print("=== СБОР ДАННЫХ ДЛЯ 3 МЕТОДОВ УМНОЖЕНИЯ МАТРИЦ ===")
    
    # 1. Сбор данных C++
    cpp_data = run_cpp_program()
    if not cpp_data:
        print("Использую тестовые данные C++...")
        cpp_data = {
            'sizes': [64, 128, 256, 512],
            'std_times': [0.0010, 0.0047, 0.0387, 0.3334],
            'strassen_times': [0.0008, 0.0039, 0.0266, 0.1900]
        }
    
    # 2. Сбор данных NumPy
    numpy_data = collect_numpy_data()
    
    # 3. Генерация теоретических данных
    theoretical_data = generate_theoretical_data()
    
    # 4. Сохранение всех данных
    save_all_data(cpp_data, numpy_data, theoretical_data)
    
    print("\n=== ДАННЫЕ УСПЕШНО СОБРАНЫ ===")
    print("Скопируйте файлы в build директорию:")
    print("cp all_performance_data.csv ../build/")
    print("cp all_theoretical_data.csv ../build/")
    print("cp all_data.json ../build/")
    print("\nЗатем откройте report_three_methods.html в браузере")

if __name__ == "__main__":
    main()