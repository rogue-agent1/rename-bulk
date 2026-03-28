# rename-bulk
Bulk rename files with pattern replacement or sequential numbering. Zero dependencies.
## Usage
```
python3 rename_bulk.py replace ./photos "IMG_" "vacation_"
python3 rename_bulk.py replace ./docs " " "_" --regex --go
python3 rename_bulk.py seq ./photos "photo_" --ext .jpg --go
```
