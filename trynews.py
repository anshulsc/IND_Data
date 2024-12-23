import json
import os
import requests
from urllib.parse import urlparse

# # Define the full path to your JSON file
# JSON_FILE_PATH = "/home/suraj/Suraj_data/INDnewscollection/indianews/indiannewsCLIP.json"

# def load_existing_json(filepath=JSON_FILE_PATH):
#     if os.path.exists(filepath):
#         with open(filepath, "r") as f:
#             try:
#                 return json.load(f)
#             except json.JSONDecodeError:
#                 print(f"Error reading {filepath}. Starting with an empty dataset.")
#     else:
#         print(f"{filepath} does not exist. Starting with an empty dataset.")
#     return {}

# def get_next_id(data):
#     try:
#         return max([int(k) for k in data.keys()], default=-1) + 1
#     except ValueError:
#         print("Error in key conversion. Starting from ID 0.")
#         return 0

# # Create folder for evidence data
# def create_evidence_directory_structure(id):
#     base_dir = f"/home/suraj/Suraj_data/INDnewscollection/indianews/evidences/{id}"
#     os.makedirs(f"{base_dir}/evidence_images", exist_ok=True)
#     return base_dir

# # Create folder for query data
# def create_query_directory_structure(id):
#     base_dir = f"/home/suraj/Suraj_data/INDnewscollection/indianews/queries/{id}"
#     os.makedirs(base_dir, exist_ok=True)
#     return base_dir



# def download_image(url, path):
#     try:
#         response = requests.get(url, timeout=7)  # Set timeout to 7 seconds
#         if response.status_code == 200:
#             with open(path, 'wb') as f:
#                 f.write(response.content)
#             return True
#     except requests.exceptions.RequestException as e:
#         print(f"Error downloading image from {url}: {e}")
#     return False


# # Function to extract domain from URL
# def get_domain(url):
#     return urlparse(url).netloc

# def append_to_json(filepath=JSON_FILE_PATH):
#     data = load_existing_json(filepath)
#     id_counter = get_next_id(data)

#     while True:
#         print(f"\nEntering data for ID: {id_counter}")
#         caption = input("Enter main caption (or 'q' to quit): ")
#         if caption.lower() == 'q':
#             break

#         # Create directories for evidence and query
#         evidence_dir = create_evidence_directory_structure(id_counter)
#         query_dir = create_query_directory_structure(id_counter)
        
#         image_link = input("Enter query image link: ")
#         # Download and save query image
#         query_image_path = f"{query_dir}/Qimage.jpg"
#         while True:
#             if download_image(image_link, query_image_path):
#                 print(f"Downloaded query image for ID {id_counter}")
#                 break  # Exit the loop once the image is successfully downloaded
#             else:
#                 print(f"Failed to download query image from {image_link}. Retrying...")

#         label = input("Is it real?: ")
#         translated = input("Is the caption translated? (yes/no, leave empty if not applicable): ").lower()
#         hindi_caption = None
#         if translated == "yes":
#             hindi_caption = input("Enter the translated caption in Hindi: ")
        

#         # --- Query section ---
#         # Download and save query caption
#         with open(f"{query_dir}/Qcaption.txt", 'w') as f:
#             f.write(caption)

        
        

#         # --- Evidence section ---
#         # Gather textual captions and evidence
#         captions = [caption]
#         domains = {0: get_domain(image_link)}
#         while True:
#             additional_caption = input("Enter additional caption (or press enter to finish): ")
#             if not additional_caption:
#                 break
#             captions.append(additional_caption)
#             domains[len(captions) - 1] = get_domain(image_link)

#         # Save captions_info.json
#         captions_info = {
#             "captions": captions,
#             "domains": domains
#         }
#         with open(f"{evidence_dir}/captions_info.json", 'w') as f:
#             json.dump(captions_info, f, indent=4)

#         # Download image evidence
#         image_count = 1
#         while True:
#             image_url = input(f"Enter URL for image evidence {image_count} (or press enter to finish): ")
#             if not image_url:
#                 break
#             evidence_image_path = f"{evidence_dir}/evidence_images/{image_count}.jpg"
#             if download_image(image_url, evidence_image_path):
#                 print(f"Downloaded evidence image {image_count}")
#                 image_count += 1
#             else:
#                 print(f"Failed to download image from {image_url}")

#         # Add entry to JSON data
#         entry = {
#             "caption": caption,
#             "image_link": image_link,
#             "real": label.lower() == "real",
#             "id": id_counter
#         }
#         if translated == 'yes':
#             entry["translated"] = True
#             entry["hindi_caption"] = hindi_caption 
#         data[str(id_counter)] = entry
#         id_counter += 1

#         # Save JSON after each entry
#         with open(filepath, "w" , encoding='utf-8') as f:
#             json.dump(data, f, indent=4, ensure_ascii=False)
#         print(f"Entry added and saved to {filepath}")

#     print("All entries have been added to the JSON file.")

# if __name__ == "__main__":
#     append_to_json()


######################### BELOW FOR ADDING NEWS DOMAINS
import json
import os
import requests
from urllib.parse import urlparse

# Define the full path to your JSON file
JSON_FILE_PATH = "/home/suraj/Suraj_data/INDnewscollection/indianews/fake/indiannewsCLIP.json"

def load_existing_json(filepath=JSON_FILE_PATH):
    if os.path.exists(filepath):
        with open(filepath, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                print(f"Error reading {filepath}. Starting with an empty dataset.")
    else:
        print(f"{filepath} does not exist. Starting with an empty dataset.")
    return {}

def get_next_id(data):
    try:
        return max([int(k) for k in data.keys()], default=-1) + 1
    except ValueError:
        print("Error in key conversion. Starting from ID 0.")
        return 0

# Create folder for evidence data
def create_evidence_directory_structure(id):
    base_dir = f"/home/suraj/Suraj_data/INDnewscollection/indianews/fake/evidences/{id}"
    os.makedirs(f"{base_dir}/evidence_images", exist_ok=True)
    return base_dir

# Create folder for query data
def create_query_directory_structure(id):
    base_dir = f"/home/suraj/Suraj_data/INDnewscollection/indianews/fake/queries/{id}"
    os.makedirs(base_dir, exist_ok=True)
    return base_dir

def download_image(url, path):
    try:
        response = requests.get(url, timeout=7)  # Set timeout to 7 seconds
        if response.status_code == 200:
            with open(path, 'wb') as f:
                f.write(response.content)
            return True
    except requests.exceptions.RequestException as e:
        print(f"Error downloading image from {url}: {e}")
    return False

# Function to extract domain from URL
def get_domain(url):
    return urlparse(url).netloc

def append_to_json(filepath=JSON_FILE_PATH):
    data = load_existing_json(filepath)
    id_counter = get_next_id(data)

    while True:
        print(f"\nEntering data for ID: {id_counter}")
        fact_link=input("enter link for misinformation:")
        website=input("enter link for fact check website it is picked from: ")
        caption = input("Enter main caption (or 'q' to quit): ")
        if caption.lower() == 'q':
            break
        
        # Prompt for domain category
        print("Choose a domain category from the following options:")
        domain = input("Options: politics, entertainment, sports, health, business, science-technology, religion: ").lower()
        if domain not in ["politics", "entertainment", "sports", "health", "business", "science-technology", "religion"]:
            print("Invalid domain selected. Please try again.")
            continue

        # Create directories for evidence and query
        evidence_dir = create_evidence_directory_structure(id_counter)
        query_dir = create_query_directory_structure(id_counter)
        
        image_link = input("Enter query image link: ")
        label = input("Is it real?: ")
        translated = input("Is the caption translated? (yes/no, leave empty if not applicable): ").lower()
        hindi_caption = None
        if translated == "yes":
            hindi_caption = input("Enter the translated caption in Hindi: ")

        # --- Query section ---
        # Download and save query caption
        with open(f"{query_dir}/Qcaption.txt", 'w') as f:
            f.write(caption)

        # Download and save query image
        query_image_path = f"{query_dir}/Qimage.jpg"
        if download_image(image_link, query_image_path):
            print(f"Downloaded query image for ID {id_counter}")
        else:
            print(f"Failed to download query image from {image_link}")

        # --- Evidence section ---
        # Gather textual captions and evidence
        captions = [caption]
        domains = {0: get_domain(image_link)}
        while True:
            additional_caption = input("Enter additional caption (or press enter to finish): ")
            if not additional_caption:
                break
            captions.append(additional_caption)
            domains[len(captions) - 1] = get_domain(image_link)

        # Save captions_info.json
        captions_info = {
            "captions": captions,
            "domains": domains
        }
        with open(f"{evidence_dir}/captions_info.json", 'w') as f:
            json.dump(captions_info, f, indent=4)

        # Download image evidence
        image_count = 1
        while True:
            image_url = input(f"Enter URL for image evidence {image_count} (or press enter to finish): ")
            if not image_url:
                break
            evidence_image_path = f"{evidence_dir}/evidence_images/{image_count}.jpg"
            if download_image(image_url, evidence_image_path):
                print(f"Downloaded evidence image {image_count}")
                image_count += 1
            else:
                print(f"Failed to download image from {image_url}")

        # Add entry to JSON data
        entry = {
            "link":fact_link,
            "fact check website":website,
            "caption": caption,
            "image_link": image_link,
            "real": label.lower() == "real",
            "domain": domain,  # Add domain to the entry
            "id": id_counter
        }
        if translated == 'yes':
            entry["translated"] = True
            entry["hindi_caption"] = hindi_caption 
        data[str(id_counter)] = entry
        id_counter += 1

        # Save JSON after each entry
        with open(filepath, "w", encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print(f"Entry added and saved to {filepath}")

    print("All entries have been added to the JSON file.")

if __name__ == "__main__":
    append_to_json()
