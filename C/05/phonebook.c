#include <cs50.h>
#include <stdio.h>
#include <string.h>

int main(void)
{ // Open the phonebook file for appending
    FILE *file = fopen("phonebook.csv", "a");
    // Prompt the user for a name and number

    // Check if the file was opened successfullyco
    if (file == NULL)
    {
        return 1;
    }

    char *name = get_string("Name: ");
    char *number = get_string("Number: ");

    fprintf(file, "%s,%s\n", name, number);
     // Close the file
    fclose(file);

    return 0;
}
