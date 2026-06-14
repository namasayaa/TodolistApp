from datetime import datetime


class Task:
    """Merepresentasikan satu task dalam todo list."""
    def __init__(self, task_id, name, status = False, priority='medium', created_at = None):
        """
        Args:
            task_id  : id unik task (int)
            name     : nama task (str)
            status   : False = in progress, True = selesai (bool)
            priority : tingkat urgensi - low/medium/high (str)
            created_at: waktu dibuat, auto-generate kalau None (str)
        """
        self.id = task_id
        self.name = name
        self.status = status
        self.priority = priority
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M")


    def __str__(self):
        status_text = "Selesai" if self.status else "in progress"
        return f"{self.id} task {self.name}, status {status_text} tanggal {self.created_at} priority: {self.priority}"
    
    def mark_done(self):
        """Menandai task sebagai selesai."""
        self.status = True
    
class TodoApp:
    """Manager yang mengatur semua task."""
    def __init__(self):
        self.tasks = {}
        self.next_id = 1

    def add_task(self, name, priority='medium'):
        """Menambahkan task baru ke dalam dict tasks."""
        task = Task(self.next_id,name, False, priority)
        self.tasks[self.next_id] = task
        self.next_id += 1

    def show_tasks(self, status_filter):
        """Menampilkan task berdasarkan filter status."""
        if not self.tasks:
            print('tidak ada task')
        else:
            for tasks in self.tasks.values():
                if status_filter == '1':
                    print(tasks)
                elif status_filter == '2':
                    if tasks.status == False:
                        print(tasks)
                elif status_filter == '3':
                    if tasks.status == True:
                        print(tasks)

    def delete_task(self, task_id):
        """Menghapus task berdasarkan id."""
        if task_id in self.tasks:
            del self.tasks[task_id]
            print(f'task {task_id} berhasil di hapus')
        else: 
            print(f'{task_id} tidak ditemukan' )

    def complete_task(self, task_id):
        """Menandai task sebagai selesai berdasarkan id."""
        if task_id in self.tasks:
            print(f'task {task_id} berhasil di selesaikan')
            self.tasks[task_id].mark_done()
        else: 
            print(f'{task_id} tidak ditemukan' )

def main():
    myApp = TodoApp()
    while True:
            print('\n Menu TodoList \n')
            print('1. add_tasks')
            print('2. show_tasks')
            print('3. complete_task')
            print('4. delete_task')
            print('5. keluar')

            pilihan = input('\npilih yang mana: ')

            if pilihan == '1':
                input_nama = input("nama task: ")
                input_priority = input('priority: ')
                if input_priority not in ['low', 'medium', 'high']:
                    print('Warning !')
                else:
                    myApp.add_task(input_nama, input_priority)
            elif pilihan == '2':
                print('1. semua tasks')
                print('2. in progress tasks')
                print('3. done tasks')
                pilihan_filter = input('\n pilih jenis status: ')
                if pilihan_filter in [ '1', '2', '3']:
                    myApp.show_tasks(pilihan_filter)
                else:
                    print('pilihan tidak valid')
            elif pilihan == '3':
                input_id = int(input('id task yang mana: '))
                myApp.complete_task(input_id)
            elif pilihan == '4':
                input_id = int(input("id yang mana: "))
                konfimasi = input('minta konfirmasi (y/n): ')
                if konfimasi.lower() == 'y':
                    myApp.delete_task(input_id)
                else:
                    print('dibatalkan')
            elif pilihan == '5':
                break
            else:
                print('pilihan tidak valid')

if __name__ == '__main__':
    main()