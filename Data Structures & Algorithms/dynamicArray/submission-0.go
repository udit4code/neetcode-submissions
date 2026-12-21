type DynamicArray struct {
	data []int // the storage backend 
	length int // the number of active elements currently stored at the storage backend
	capacity int // the maximum number of elements data can hold before resizing (what getCapacity() returns).
}

func NewDynamicArray(capacity int) *DynamicArray {
	if capacity <= 0 {
		panic("capacity must be greater than 0")
	}
	object := &DynamicArray{
		capacity : capacity,
		length : 0,
		data:     make([]int, capacity),
	}
	return object
}

func (da *DynamicArray) Get(idx int) int {
	return da.data[idx]
}

func (da *DynamicArray) Set(idx int, value int) {
	da.data[idx] = value
}

func (da *DynamicArray) Pushback(value int) {
	if da.length == da.capacity {
		da.resize()
	}
	da.data[da.length] = value
	da.length += 1
}

func (da *DynamicArray) Popback() int {
	da.length -= 1
	poppedValue := da.data[da.length]
	return poppedValue
}

func (da *DynamicArray) resize() {
	da.capacity *= 2
	newData := make([]int, da.capacity)
	copy(newData, da.data[:da.length])
	da.data = newData
}

func (da *DynamicArray) GetSize() int {
	return da.length
}

func (da *DynamicArray) GetCapacity() int {
	return da.capacity
}
