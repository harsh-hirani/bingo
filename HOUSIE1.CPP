#include <stdio.h>
#include <conio.h>
#include <stdlib.h>
#include <time.h>
#define NWL printf("\n");

int freq[9][2] = { {1,9}, {10,19} , {20,29} , {30,39} , {40,49} , {50,59} , {60,69} , {70,79} , {80,90}}, colpos[9], n[9], tickno[15], r[3] = {0}, tickpos[3][9] = {0};
char no[90][3] = { "01","02","03","04","05","06","07","08","09", "10","11","12","13","14","15","16","17","18","19", "20","21","22","23","24","25","26","27","28","29", "30","31","32","33","34","35","36","37","38","39", "40","41","42","43","44","45","46","47","48","49","50","51","52","53","54","55","56","57","58","59","60","61","62","63","64","65","66","67","68","69","70","71","72","73","74","75","76","77","78","79","80","81","82","83","84","85","86","87","88","89","90" };
char flname[50]="", ch, wrong;
FILE * fpw;

int totrec = 0, tickreq, i, j, k, tot15pos, count2, a,b, tmpno,cnt ;

void initcolpos(void)
{
	for(i = 0; i < 9; i++)
		colpos[i] = 1;
}

void printvar(void)
{
	printf("total15pos = %d\nr[3] = ",tot15pos);
	for(i=0;i<3;i++)
		printf("%d ",r[i]);
	printf("\ntickno[15] = { ");
	for(i=0;i<15;i++)
		printf("%d,",tickno[i]);
	printf("\b}");
	printf("\ncolpos[9] = {");
	for(i=0;i<9;i++)
		printf("%d,",colpos[i]);
	printf("\b}\ncount2 = %d\n",count2);
	printf("\ntickpos[3][9]\n");
	for(i=0;i<3;i++)
	{
		for(j=0;j<9;j++)
			printf("%2d ",tickpos[i][j]);
		NWL
	}
	getch();
}

void sorttickno(void)
{
	for(i=0;i<14;i++)
		for(j=i+1;j<15;j++)
			if ( tickno[i] > tickno[j])
			{
				int t = tickno[i];
				tickno[i] = tickno[j];
				tickno[j] = t;
			}
}

void position_into_3by9_matrix(void)
{
	int strtpos = 0;
	for(i=0; i< 9; i++)
	{
		if (colpos[i] == 3)
		{
			for(j=0;j<3;j++)
			{
				tickpos[j][i] = tickno[strtpos+j];
				r[j] = r[j] + 1;
			}
		}
		strtpos += colpos[i];
	}
//	printvar();
	strtpos = 0;
	for(i=0; i< 9; i++)
	{
		if (colpos[i] == 2)
		{
			cnt = 0;
			for(j=0;j<3;j++)
			{
				if (tickpos[j][i] == 0 && r[j] < 5)
				{
					tickpos[j][i] = tickno[strtpos+j];
					r[j] = r[j] + 1;
					cnt++;
					if (cnt == 2)
						break;
				}
			}
		}
		strtpos += colpos[i];
	}
//	printvar();
	strtpos = 0;
	for(i=0; i< 9; i++)
	{
		if (colpos[i] == 1)
		{
			cnt = 0;
			for(j=0;j<3;j++)
			{
				if (tickpos[j][i] == 0 && r[j] < 5)
				{
					tickpos[j][i] = tickno[strtpos];
					r[j] = r[j] + 1;
					cnt++;
				}
				if (cnt == 1)
					break;
			}
		}
		strtpos += colpos[i];
	}
}

void init(void)
{
	initcolpos();
	for(i=0;i<3;i++)
	{
		r[i] = 0;
		for(j=0;j<9;j++)
		{
			tickpos[i][j] = 0;
		}
	}

	for(i=0;i<9;i++)
	{
		n[i] = 1;
	}

	for(i=0;i<15;i++)
	{
		tickno[i] = 0;
	}

}

int main()
{
	// clrscr();
	time_t t;
	srand((unsigned) time(&t));
	printf("This program generates Housie Tickets and writes in the file.\nHow Many tickets (0 to quit) ??? ");
	scanf("%d",&tickreq);
	if (tickreq <= 0)
		return 0;
	// flushall();
	printf("Enter File Name:");
	gets(flname);
	if ((fpw = fopen(flname,"a")) == NULL)
	{
		printf("Can't open %s file...\nQuitting the program...",flname);
		getch();
		return 0;
	}

	for(totrec = 1;totrec <= tickreq; totrec++)
	{
		init();

		char restart = 'n';
		do
		{
//		printvar();
			restart = 'n';
			initcolpos();
			tot15pos = 9;
			count2 = 0;

			do
			{
				a = rand() % 2 + 1;
				b = rand() % 9 + 1;
//			printf("%d %d\t",a,b);
				if ( a == 2)
				{
					count2++;
					if (count2 > 5)
					{
//					printf("\nRestarting 1");
						restart = 'y';
						break;
					}
				}
				if ((colpos[b-1] + a > 3) || (tot15pos + a > 15))
				{
//					printf("\nRestarting 2");
/*					if (colpos[b-1] + a > 3)
						printf("\ncolpos[b-1] + a > 3");
					if (tot15pos + a > 15)
						printf("\ntot15pos + a > 15");
*/						restart = 'y';
						break;
				}
				else
				{
					tot15pos += a;
					colpos[b-1] += a;
				}
			} while (tot15pos < 15 && restart == 'n');
			if (restart == 'n')
			{
				int c2 = 0;
				for(i=0;i<9;i++)
					if (colpos[i] == 2)
						c2++;
				if(c2 > 5)
					restart = 'y';
			}
		} while (restart == 'y');
//	printvar();

		k = -1;
		for(i=0;i<9;i++)
		{
			for(j=0;j<colpos[i];j++)
			{
				k++;
				do
				{
					wrong = 'f';
					do
					{
						tmpno = (rand() % freq[i][1]) + 1;
					} while ( tmpno < freq[i][0] || tmpno > freq[i][1]);
					for(int m = 0; m < k; m++)
						if ( tickno[m] == tmpno)
							wrong = 't';
				} while ( wrong == 't');
				tickno[k] = tmpno;
			}
		}
		sorttickno();
		position_into_3by9_matrix();
//        writeintofile();

		printvar();
	}

	fclose(fpw);
	getch();
	return 0;
}