#include <iostream>
#include <fstream>
#include <vector>
#include <chrono>
#include <algorithm>
#include <string>
#include <sstream>

using namespace std;
using namespace std::chrono;

// ==================== HEAP SORT ====================
void heapify(vector<int> &arr, int n, int i)
{
    int largest = i;
    int left = 2 * i + 1;
    int right = 2 * i + 2;

    if (left < n && arr[left] > arr[largest])
        largest = left;

    if (right < n && arr[right] > arr[largest])
        largest = right;

    if (largest != i)
    {
        swap(arr[i], arr[largest]);
        heapify(arr, n, largest);
    }
}

void heapSort(vector<int> &arr)
{
    int n = arr.size();

    for (int i = n / 2 - 1; i >= 0; i--)
        heapify(arr, n, i);

    for (int i = n - 1; i > 0; i--)
    {
        swap(arr[0], arr[i]);
        heapify(arr, i, 0);
    }
}

// ==================== COUNTING SORT ====================
void countingSort(vector<int> &arr)
{
    if (arr.empty())
        return;

    int max_val = *max_element(arr.begin(), arr.end());
    int min_val = *min_element(arr.begin(), arr.end());
    int range = max_val - min_val + 1;

    vector<int> count(range, 0);
    vector<int> output(arr.size());

    for (int i = 0; i < arr.size(); i++)
        count[arr[i] - min_val]++;

    for (int i = 1; i < range; i++)
        count[i] += count[i - 1];

    for (int i = arr.size() - 1; i >= 0; i--)
    {
        output[count[arr[i] - min_val] - 1] = arr[i];
        count[arr[i] - min_val]--;
    }

    for (int i = 0; i < arr.size(); i++)
        arr[i] = output[i];
}

// ==================== RADIX SORT ====================
void countingSortForRadix(vector<int> &arr, int exp)
{
    int n = arr.size();
    vector<int> output(n);
    vector<int> count(10, 0);

    for (int i = 0; i < n; i++)
        count[(arr[i] / exp) % 10]++;

    for (int i = 1; i < 10; i++)
        count[i] += count[i - 1];

    for (int i = n - 1; i >= 0; i--)
    {
        output[count[(arr[i] / exp) % 10] - 1] = arr[i];
        count[(arr[i] / exp) % 10]--;
    }

    for (int i = 0; i < n; i++)
        arr[i] = output[i];
}

void radixSort(vector<int> &arr)
{
    if (arr.empty())
        return;

    // Handle negative numbers by separating them
    vector<int> positive, negative;
    for (int num : arr)
    {
        if (num >= 0)
            positive.push_back(num);
        else
            negative.push_back(-num);
    }

    // Sort positive numbers
    if (!positive.empty())
    {
        int max_val = *max_element(positive.begin(), positive.end());
        for (int exp = 1; max_val / exp > 0; exp *= 10)
            countingSortForRadix(positive, exp);
    }

    // Sort negative numbers
    if (!negative.empty())
    {
        int max_val = *max_element(negative.begin(), negative.end());
        for (int exp = 1; max_val / exp > 0; exp *= 10)
            countingSortForRadix(negative, exp);
        reverse(negative.begin(), negative.end());
    }

    // Combine results
    arr.clear();
    for (int i = negative.size() - 1; i >= 0; i--)
        arr.push_back(-negative[i]);
    for (int num : positive)
        arr.push_back(num);
}

// ==================== SHELL SORT ====================
void shellSort(vector<int> &arr)
{
    int n = arr.size();

    // Start with a big gap, then reduce the gap
    for (int gap = n / 2; gap > 0; gap /= 2)
    {
        for (int i = gap; i < n; i++)
        {
            int temp = arr[i];
            int j;
            for (j = i; j >= gap && arr[j - gap] > temp; j -= gap)
                arr[j] = arr[j - gap];
            arr[j] = temp;
        }
    }
}

// ==================== UTILITY FUNCTIONS ====================
vector<int> readTestCase(const string &filename)
{
    vector<int> arr;
    ifstream file(filename);

    if (!file.is_open())
    {
        cerr << "Error opening file: " << filename << endl;
        return arr;
    }

    string line;
    while (getline(file, line))
    {
        istringstream iss(line);
        int num;
        while (iss >> num)
        {
            arr.push_back(num);
        }
    }

    file.close();
    return arr;
}

bool isSorted(const vector<int> &arr)
{
    for (size_t i = 1; i < arr.size(); i++)
    {
        if (arr[i] < arr[i - 1])
            return false;
    }
    return true;
}

double measureTime(void (*sortFunc)(vector<int> &), vector<int> arr)
{
    auto start = high_resolution_clock::now();
    sortFunc(arr);
    auto end = high_resolution_clock::now();

    if (!isSorted(arr))
    {
        cerr << "Warning: Array not properly sorted!" << endl;
    }

    duration<double, milli> duration = end - start;
    return duration.count();
}

// ==================== MAIN ====================
int main(int argc, char *argv[])
{
    if (argc != 3)
    {
        cerr << "Usage: " << argv[0] << " <algorithm> <test_file>" << endl;
        cerr << "Algorithms: heap, counting, radix, shell" << endl;
        return 1;
    }

    string algorithm = argv[1];
    string testFile = argv[2];

    vector<int> arr = readTestCase(testFile);

    if (arr.empty())
    {
        cerr << "Failed to read test case or empty array" << endl;
        return 1;
    }

    double time_ms = 0.0;

    if (algorithm == "heap")
    {
        time_ms = measureTime(heapSort, arr);
    }
    else if (algorithm == "counting")
    {
        time_ms = measureTime(countingSort, arr);
    }
    else if (algorithm == "radix")
    {
        time_ms = measureTime(radixSort, arr);
    }
    else if (algorithm == "shell")
    {
        time_ms = measureTime(shellSort, arr);
    }
    else
    {
        cerr << "Unknown algorithm: " << algorithm << endl;
        return 1;
    }

    cout << time_ms << endl;

    return 0;
}
