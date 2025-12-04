def load_raw_lines(filename):
    raw_lines_list=[]
    try:
        with open(filename,"r") as filee:
            lines=filee.readlines()
            for line in lines:
                raw_lines_list.append(line)
    except FileNotFoundError:
        print("An error occured! File not Found!")
        return []
    return raw_lines_list
def clean_inventory_item(line):
    line=line.strip()
    line=line.replace("*","")
    if not line:
       return None
    if "|" in line:
        parts=line.split("|")
    else:
        return None

    if len(parts)!=2:
        return None
    
    raw_name=parts[0].strip()

    name_with_spaces=raw_name.replace("-"," ")

    clean_name=name_with_spaces.title()

    raw_weight=parts[1].strip()

    weight_str=raw_weight.lower().replace("kg","").strip()

    try:
        weight=float(weight_str)
    except ValueError:
        return None
    return (clean_name,weight)
def build_inventory(raw_lines):
    inventory=[]
    for line in raw_lines:
        item=clean_inventory_item(line)
        if item is not None:
            inventory.append(item)
    return inventory

def clean_student_record(line):
    line=line.strip()
    if not line:
        return None
    
    if ";" in line:
        parts=line.split(";")
    else:
        return None
    
    if len(parts)!=3:
        return None
    #NAME PART
    raw_name=parts[0].strip()
    name_parts=raw_name.split()
    clean_name_words=[]
    for word in name_parts:
        clean_name_words.append(word.capitalize())
    name=" ".join(clean_name_words)

    #HOUSE PART
    raw_house=parts[1].strip()
    house=raw_house.replace("House ","").replace("house ","").strip()
    house=house.capitalize()
    #SCORE PART
    raw_score=parts[2].strip()
    if "score=" not in raw_score:
        return None
    score_str=raw_score.replace("score=","")

    try:
        score=int(score_str)
        if score<0 or score>100:
            return None
    except ValueError:
        return None
    return (name,house,score)

    


def build_student_list(raw_lines):
    students=[]
    for line in raw_lines:
        student=clean_student_record(line)
        if student is not None:
            students.append(student)
    return students

def compute_inventory_stats(inventory):
    valid_count=0
    total_weight=0
    heaviest_item=None
    max_weight=-1
    if not inventory:
        print("N/A")
        return
    for item in inventory:
        name=item[0]
        weight=item[1]
        total_weight+=weight
        if weight>max_weight:
            max_weight=weight
            heaviest_item=(name,weight)
        valid_count+=1
    print(f"Total number of valid items: {valid_count}")
    print(f"Total weight of all items: {total_weight:.2f}")
    if heaviest_item:
        print(f"Heaviest Item | Name:{heaviest_item[0]} | Weight: {heaviest_item[1]}")
    


def compute_student_stats(students):
    total_students=0
    passed_students=0
    total_score=0
    max_grade=-1
    top_guy=None
    house_list=[]
    if not students:
        print("N/A")
        return
    for student in students:
        student_name=student[0]
        house=student[1]
        score=student[2]
        total_score+=score
        if house not in house_list:
            house_list.append(house)
        if score>=60:
            passed_students+=1
        if score>max_grade:
            max_grade=score
            top_guy=(student_name,house,score)
        total_students+=1
    house_list.sort()
    if total_students>0:
        avg=total_score/total_students
    else:
        avg=0
    print(f"Total number of students: {total_students}")
    print(f"Number of passed students: {passed_students}")
    print(f"Average score of students: {avg:.1f}")
    if top_guy:
        print(f"Top Student | Name: {top_guy[0]} | Score: {top_guy[2]} | House: {top_guy[1]}")
    print("="*20)
    print("House Distribution")
    print("="*20)
    house_list_count=[0]*len(house_list)
    for student in students:
        house=student[1]
        if house in house_list:
            indexing_house=house_list.index(house)
            house_list_count[indexing_house]+=1
    for i in range(len(house_list)):
        print(f"House: {house_list[i]} | Students:{house_list_count[i]}")
        
def print_report(inventory,students):
    print("="*50)
    print("Astra Academy Exploration Report")

    print("="*50)
    print("Inventory Summary")
    print("="*50)
    compute_inventory_stats(inventory)
    
    print("\n")
    print("-"*50)

    print("Student Performance")
    
    compute_student_stats(students)
    
    print("-"*50)
    print("End of Report")
def main():
    inv_file="inventory_data.txt"
    students_file="students_data.txt"

    inv_raw_lines=load_raw_lines(inv_file)
    students_raw_lines=load_raw_lines(students_file)

    inventory_list=build_inventory(inv_raw_lines)
    students_list=build_student_list(students_raw_lines)

    print_report(inventory=inventory_list,students=students_list)

if __name__=="__main__":
    main()